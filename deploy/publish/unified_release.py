"""Run the protected manifest release on the host, under the existing SSM release lock."""

import argparse
import hmac
import re
from base64 import b64encode
from pathlib import Path
import tempfile
from xml.etree import ElementTree

import ci_release as ci
import manifest
import release_manifest
from release_environment import Target
from promote import EDITORIAL_PATH, OwnerSession, batch_path, canonical_form, inspect_batch_detail

PREFIX = "unified"
POLICY = "guide-release-v2"


def read_audit(slug):
    ci.require(manifest.valid_slug(slug), "Invalid audited slug.")
    sql = f"""
BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;
SELECT json_build_object(
 'batches', coalesce((SELECT json_agg(json_build_object('batchId',b.id,'sourceRevisionId',b.source_revision_id,
     'status',b.status,'idempotencyKey',b.idempotency_key,'sourceVersion',b.source_version,'policyVersion',b.policy_version,
     'validFrom',b.valid_from,'validUntil',b.valid_until,'approvedBy',b.approved_by,'parent',r.based_on_revision_id)
     ORDER BY b.created_at DESC,b.id DESC) FROM guide_content_batch b JOIN guide_revision r ON r.id=b.source_revision_id
     WHERE b.slug='{slug}'),'[]'),
 'history', coalesce((SELECT json_agg(json_build_object('id',p.id,'revision',p.revision_id,'endedAt',p.ended_at,
     'endedReason',p.end_reason,'actor',p.published_by,'verifiedOn',p.verified_on,'checklist',p.checklist_id))
     FROM guide_publication p WHERE p.slug='{slug}'),'[]'),
 'pointers', coalesce((SELECT json_object_agg(c.locale,json_build_object('batchId',c.batch_id,
     'localeRevisionId',r.id,'contentHash',r.content_hash,'sourceRevisionId',r.source_revision_id))
     FROM guide_locale_current c JOIN guide_locale_revision r ON r.id=c.locale_revision_id WHERE c.slug='{slug}'),'{{}}'),
 'reviewEvidence', coalesce((SELECT json_agg(json_build_object('locale',r.locale,'localeRevisionId',r.id,
     'contentHash',r.content_hash,'reviewer',r.reviewer,'reviewedAt',r.reviewed_at,'reviewResult',r.review_result::text))
     FROM guide_locale_revision r WHERE r.batch_id=(SELECT id FROM guide_content_batch WHERE slug='{slug}'
        ORDER BY created_at DESC,id DESC LIMIT 1)), '[]'),
 'revisions', coalesce((SELECT json_agg(json_build_object('id',id,'hash',draft_digest,
     'parent',based_on_revision_id)) FROM guide_revision WHERE slug='{slug}'),'[]'),
 'guideExists', EXISTS (SELECT 1 FROM guide WHERE slug='{slug}'));
COMMIT;
"""
    return ci.read_json(ci.run("docker", "compose", "exec", "-T", "db", "psql", "-XqAt", "-v", "ON_ERROR_STOP=1",
                               "-U", "postgres", "-d", "life_in_uk", input=sql.encode(), purpose="Unified read-only audit"))


def signed_scope(authorization, raw, archive_sha, version, manifest_sha, target):
    request = {"authorization": authorization, "manifest": b64encode(raw).decode()}
    reader = OwnerSession(8080, secure_cookie=True)
    try:
        claim = reader.request("POST", "/api/editorial/guide-batches/release/validate", request)
    finally:
        reader.close()
    ci.require(claim["audience"] == target.audience and claim["packageSha256"] == archive_sha and claim["packageVersion"] == version
               and claim["manifestSha256"] == manifest_sha, "Signed release does not match the immutable SSM inputs.")
    return request, claim


def selected(state, slug, entry, release):
    latest = state["batches"][0] if state["batches"] else None
    parent = entry["predecessor"]
    if entry["adoptDigest"] is not None:
        ci.require(latest and latest["status"] in {"READY", "PUBLISHED"}
                   and len(state["reviewEvidence"]) == 5 and all(row["reviewedAt"] and row["reviewResult"]
                       for row in state["reviewEvidence"])
                   and release_manifest.adoption_digest(latest, state["reviewEvidence"]) == entry["adoptDigest"],
                   f"{slug}: exact staged adoption fingerprint differs.")
        use = latest
    else:
        use = latest if latest and latest["idempotencyKey"] == key(release, slug) else None
    ci.require(not any(row["status"] in {"DRAFT", "READY", "APPROVED"} and row != use for row in state["batches"]),
               f"{slug}: unrelated pending batch exists.")
    ci.require(use is None or (use["status"] in {"DRAFT", "READY", "PUBLISHED"}
               and use["parent"] == (parent and parent["sourceRevisionId"])), f"{slug}: the candidate parent or status differs.")
    if use is None:
        ci.require(not any(r["hash"] == entry["variants"]["zh-CN"]["contentSha256"] for r in state["revisions"]),
                   f"{slug}: matching source already exists outside the approved batch.")
        ci.require(parent is not None or not state["revisions"], f"{slug}: new Guide already has revision history.")
    else:
        ci.require(any(r["id"] == use["sourceRevisionId"] and r["parent"] == use["parent"]
                       and r["hash"] == entry["variants"]["zh-CN"]["contentSha256"] for r in state["revisions"]),
                   f"{slug}: exact source revision is missing from history.")
    history = state["history"]
    current = next((row for row in history if row["endedAt"] is None), None)
    if use and use["status"] == "PUBLISHED":
        ci.require(current and current["revision"] == use["sourceRevisionId"]
                   and current["actor"] == use["approvedBy"] and owned(current["actor"], release),
                   f"{slug}: published batch belongs to another authorization.")
    elif parent is None:
        ci.require(not history and not state["guideExists"] and not state["pointers"],
                   f"{slug}: a new Guide already has public state or history.")
    else:
        ci.require(current and current["revision"] == parent["sourceRevisionId"]
                   and set(state["pointers"]) == set(ci.LOCALES)
                   and all(row["sourceRevisionId"] == parent["sourceRevisionId"]
                           and row["contentHash"] == parent["contentHashes"][locale]
                           for locale, row in state["pointers"].items()), f"{slug}: pinned predecessor changed.")
    return use, current


def owned(actor, release):
    return actor and re.fullmatch(r"github:[1-9][0-9]{0,14}:[1-9][0-9]{0,4}:" + release.manifest_hash, actor)


def key(release, slug):
    return release.identity.release + ":" + ci.digest(slug.encode())


def details(session, slug, guides, row, release):
    data = session.request("GET", batch_path(row["batchId"]))
    identity = ci.BatchIdentity(row["sourceVersion"], row["policyVersion"], release.identity.valid_from)
    if row["idempotencyKey"] == key(release, slug):
        ci.require(identity == release.identity, f"{slug}: staged release identity differs.")
    receipt = inspect_batch_detail(data, slug, guides, row["batchId"],
                                   statuses={row["status"]}, reviewed=None, identity=identity)
    return data, receipt


def stage_one(session, slug, guides, entry, row, release):
    if row is None:
        parent = entry["predecessor"]
        record = session.request("POST", EDITORIAL_PATH + "/batches", {
            "idempotencyKey": key(release, slug), "policyVersion": POLICY, "sourceVersion": release.identity.release,
            "validFrom": release.identity.valid_from, "validUntil": None, "basedOnRevisionId": parent and parent["sourceRevisionId"],
            "source": guides["zh-CN"][0],
        })
        row, _ = selected(read_audit(slug), slug, entry, release)
        ci.require(row and row["batchId"] == record["batchId"], f"{slug}: created a competing source revision.")
    data, receipt = details(session, slug, guides, row, release)
    if set(receipt["locales"]) == {"zh-CN"} and row["status"] == "DRAFT":
        path = batch_path(row["batchId"])
        template = session.request("GET", path + "/translation-export")["responseTemplate"]
        pins = {k: receipt[k] for k in ("batchId", "sourceRevisionId", "sourceContentHash")}
        ci.require(template["contractVersion"] == "translation-package-v1" and all(template[k] == val for k, val in pins.items())
                   and sorted(t["locale"] for t in template["translations"]) == sorted(set(ci.LOCALES) - {"zh-CN"}),
                   f"{slug}: translation template changed.")
        for t in template["translations"]:
            ci.require(all(t[k] == pins[k] for k in ("sourceRevisionId", "sourceContentHash")),
                       f"{slug}: translation source changed.")
            t["guide"] = guides[t["locale"]][0]
        session.request("POST", path + "/translations/import", template)
        data, receipt = details(session, slug, guides, row, release)
    ci.require(set(receipt["locales"]) == set(ci.LOCALES), f"{slug}: missing staged variants.")
    return data, receipt


def inventory(articles, public_slugs, target):
    domain = {slug: manifest.DOMAINS[entry["category"]] for slug, entry in articles.items()}
    unrelated, counts = {}, {}
    for path in ("/api/owner/editorial/session", "/api/editorial/guide-batches/release/validate"):
        ci.edge(path, 404, host=target.host)
    for locale in ci.LOCALES:
        rows = manifest.read_json(ci.edge(f"/api/guides/locales/{locale}", 200, host=target.host))
        views = {row["slug"]: row for row in rows}
        ci.require(len(views) == len(rows) and set(views) & articles.keys() == public_slugs
                   and all(views[s]["category"] == articles[s]["category"] for s in public_slugs),
                   f"{locale}: public catalogue scope mismatch.")
        counts[locale] = len(rows)
        unrelated[locale] = [views[s] for s in sorted(views.keys() - articles.keys())]
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    sitemap = ElementTree.fromstring(ci.local_reader("/sitemap.xml", 200))
    rows = sitemap.findall(ns + "url")
    urls = {row.findtext(ns + "loc"): row for row in rows}
    ci.require(sitemap.tag == ns + "urlset" and len(rows) == len(urls), "Invalid loopback sitemap.")
    for slug, section in domain.items():
        expected = {("en-GB" if locale == "en" else locale, f"{target.origin}/{locale}/{section}/{slug}")
                    for locale in ci.LOCALES}
        expected.add(("x-default", f"{target.origin}/zh-CN/{section}/{slug}"))
        for _, href in expected:
            ci.require((href in urls) == (slug in public_slugs), f"{slug}: loopback sitemap scope mismatch.")
            if slug in public_slugs:
                links = urls[href].findall("{http://www.w3.org/1999/xhtml}link")
                ci.require(len(links) == len(expected) and all(a.get("rel") == "alternate" for a in links)
                           and {(a.get("hreflang"), a.get("href")) for a in links} == expected,
                           f"{slug}: loopback alternate mismatch.")
    return unrelated, counts


def public_variant(slug, locale, source, want, draft, category, target):
    row = manifest.read_json(ci.edge(f"/api/guides/{slug}/locales/{locale}", 200, host=target.host))
    ci.require(row["sourceRevisionId"] == source and row["contentHash"] == want and row["locale"] == locale
               and row["guide"]["slug"] == slug and row["guide"]["category"] == category,
               f"{slug}/{locale}: public source or content hash differs.")
    if draft is not None:
        projected = {**row["guide"], "status": "DRAFT", "publishedAt": None, "updatedAt": draft["updatedAt"]}
        ci.require(ci.digest(canonical_form(projected).encode()) == want, f"{slug}/{locale}: public body differs.")


def review_findings(manifest_sha, verified_on):
    return [{"source": "Reviewed main release manifest and technical editorial validation",
             "manifestSha256": manifest_sha, "verifiedOn": verified_on,
             "limitations": "Independent professional and fluent human-language review are outside this technical check."}]


def review_jobs(data, receipt, entry, findings):
    pending = []
    for row in data["locales"]:
        locale = row["locale"]
        if row["reviewStatus"] == "PENDING" and row["reviewedHash"] is None:
            ci.require(entry["adoptDigest"] is None, "Adopted review went missing.")
            pending.append(locale)
        else:
            ci.require(row["reviewStatus"] == "PASSED" and row["reviewedHash"] == receipt["locales"][locale]["contentHash"]
                       and row["reviewer"] == ci.REVIEW_SERVICE_ACTOR
                       and (entry["adoptDigest"] is not None or manifest.read_json(row["reviewResult"]) == findings),
                       "Review does not match the approved release.")
    return pending


def runner_proof(target, authorization, backup, import_sha, receipt, runner_key):
    raw = ci.encoded({"purpose": "editorial-publication-v1", "audience": target.audience,
                      "authorizationSha256": ci.digest(authorization.encode()), "backupName": backup["name"],
                      "backupSha256": backup["sha256"], "importReceiptSha256": import_sha,
                      "checkpoint": {field: receipt[field] for field in ("batchId", "sourceRevisionId", "locales")}})
    return {"runnerProof": b64encode(raw).decode(), "runnerMac": hmac.digest(runner_key, raw, "sha256").hex()}


def run_release(archive_sha, version, manifest_sha, authorization, directory, target):
    archive = directory / "package.zip"
    ci.fetch("packages", archive_sha, version, archive, prefix=PREFIX, target=target)
    meta, raw, package = release_manifest.load(archive, manifest_sha)
    request, claim = signed_scope(authorization, raw, archive_sha, version, manifest_sha, target)
    articles = meta["articles"]
    identity = ci.BatchIdentity("unified:" + manifest_sha, POLICY, meta["validFrom"])
    release = ci.Release(PREFIX, "", frozenset(package), identity, manifest_sha)
    states = {slug: read_audit(slug) for slug in package}
    chosen = {s: selected(states[s], s, articles[s], release) for s in package}
    previous = {s: pub for s, (_, pub) in chosen.items() if pub is not None}
    committed = {s for s, (row, _) in chosen.items() if row and row["status"] == "PUBLISHED"}
    before, before_counts = inventory(articles, set(previous), target)
    for slug, entry in articles.items():
        for locale in ci.LOCALES:
            if slug in committed:
                draft, hashed = package[slug][locale]
                public_variant(slug, locale, previous[slug]["revision"], hashed, draft, entry["category"], target)
            elif entry["predecessor"] is not None:
                parent = entry["predecessor"]
                public_variant(slug, locale, parent["sourceRevisionId"], parent["contentHashes"][locale], None, entry["category"], target)
            else:
                ci.edge(f"/api/guides/{slug}/locales/{locale}", 404, host=target.host)
    backup = ci.backup("pre-unified-editorial", target=target)
    findings = review_findings(manifest_sha, meta["verifiedOn"])
    must_resume = committed or any(row and articles[s]["adoptDigest"] is None
                                   and any(r["reviewedAt"] for r in states[s]["reviewEvidence"])
                                   for s, (row, _) in chosen.items())
    staged, pending = {}, {}
    import_sha = ci.import_checkpoint(directory, archive_sha, version, release, target=target) if must_resume else None
    pinned = ci.load_import_receipt(directory, archive_sha, import_sha, release, target=target) if import_sha else None
    with ci.owner_session("DRAFT") as session:
        # Validate every existing candidate before staging any of the missing Guides.
        for slug, (row, _) in chosen.items():
            if row:
                detail, receipt = details(session, slug, package[slug], row, release)
                if pinned:
                    ci.require(receipt == pinned[slug], f"{slug}: immutable receipt differs from destination.")
                review_jobs(detail, receipt, articles[slug], findings)
            else:
                ci.require(pinned is None, f"{slug}: checkpointed batch disappeared.")
        for slug, (row, _) in chosen.items():
            detail, receipt = stage_one(session, slug, package[slug], articles[slug], row, release)
            staged[slug] = receipt
            pending[slug] = review_jobs(detail, receipt, articles[slug], findings)
    if import_sha is None:
        candidate = ci.save_receipt({"release": identity.release, "packageSha256": archive_sha,
                                    "backup": backup, "batches": staged}, directory, "receipts", prefix=PREFIX, target=target)
        import_sha = ci.import_checkpoint(directory, archive_sha, version, release, candidate, target=target)
        pinned = ci.load_import_receipt(directory, archive_sha, import_sha, release, target=target)
    ci.require(pinned == staged, "Unified staged receipt differs from the immutable checkpoint.")

    runner_key = ci.credential("release-runner")
    ci.require(re.fullmatch(ci.HEX, runner_key), "Invalid independent runner key.")
    service = OwnerSession(8080, secure_cookie=True)
    try:
        if any(pending.values()):
            token = ci.credential("review")
            for slug, locales in pending.items():
                for locale in locales:
                    reviewed = staged[slug]["locales"][locale]["contentHash"]
                    service.request("POST", f"/api/editorial/guide-batches/{staged[slug]['batchId']}/reviews/{locale}",
                                    {"contentHash": reviewed, "passed": True, "findings": findings}, bearer=token)
        # Attest only after the verified backup and immutable checkpoint agree with the stage receipts.
        for slug, receipt in staged.items():
            proof = runner_proof(target, authorization, backup, import_sha, receipt, bytes.fromhex(runner_key))
            result = service.request("POST", f"/api/editorial/guide-batches/{receipt['batchId']}/publish-release",
                                     {**request, **proof})
            ci.require(result["status"] == "PUBLISHED" and result["batchId"] == receipt["batchId"],
                       f"{slug}: protected publication response differs.")
            print(f"Verified publication transaction for {slug}", flush=True)
    finally:
        service.close()

    result = {}
    for slug, entry in articles.items():
        state = read_audit(slug)
        row, current = selected(state, slug, entry, release)
        parent = entry["predecessor"]
        checklist = "family-visa-v1" if entry["category"] in manifest.IMMIGRATION else "standard-v1"
        receipt = staged[slug]
        ci.require(row["status"] == "PUBLISHED" and current["verifiedOn"] == meta["verifiedOn"]
                   and current["checklist"] == checklist and current["revision"] == receipt["sourceRevisionId"]
                   and state["pointers"] == {loc: {**v, "batchId": row["batchId"], "sourceRevisionId": row["sourceRevisionId"]}
                                             for loc, v in receipt["locales"].items()},
                   f"{slug}: committed history or locale pointers differ.")
        replaced = None
        if parent is not None:
            history = [h for h in state["history"] if h["revision"] == parent["sourceRevisionId"]]
            ci.require(len(history) == 1 and history[0]["endedAt"] and history[0]["endedReason"] == "REPLACED",
                       f"{slug}: predecessor history does not record replacement.")
            replaced = history[0]["id"]
        for locale, (draft, hashed) in package[slug].items():
            public_variant(slug, locale, receipt["sourceRevisionId"], hashed, draft, entry["category"], target)
        result[slug] = {"publicationId": current["id"], "supersededPublicationId": replaced, "actor": current["actor"],
                        "reviewEvidence": state["reviewEvidence"]}
    after, counts = inventory(articles, set(articles), target)
    ci.require(before == after and all(counts[loc] == before_counts[loc] + len(articles) - len(previous)
                                      for loc in ci.LOCALES), "Unexpected catalogue change during publication.")
    return ci.save_receipt({"authorization": claim, "importReceiptSha256": import_sha, "backup": backup,
                           "publications": result, "batches": staged, "catalogueCounts": counts},
                          directory, "publications", prefix=PREFIX, target=target)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive")
    parser.add_argument("version")
    parser.add_argument("manifest")
    parser.add_argument("authorization")
    args = parser.parse_args()
    try:
        target = Target.installed()
        target.require_account(ci.run("aws", "sts", "get-caller-identity", purpose="Verify fixed runner AWS account"))
        ci.host_ready()
        with tempfile.TemporaryDirectory(prefix="lifeinuk-unified-") as tmp:
            receipt = run_release(args.archive, args.version, args.manifest, args.authorization, Path(tmp), target)
        print(f"RESULT unified receipt_sha256={receipt}")
    except ci.Refused as problem:
        parser.exit(1, f"Unified editorial release refused: {problem}\n")
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError, ElementTree.ParseError):
        parser.exit(1, "Unified editorial release failed; reconcile with the pinned private checkpoint before retrying.\n")


if __name__ == "__main__":
    main()
