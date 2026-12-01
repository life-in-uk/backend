"""Run the protected manifest release on the host, under the existing SSM release lock."""

import argparse
import re
from base64 import b64encode
from pathlib import Path
import tempfile
from xml.etree import ElementTree

import ci_release as ci
import manifest
import release_manifest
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


def inventory(articles, public_slugs):
    domain = {slug: manifest.DOMAINS[entry["category"]] for slug, entry in articles.items()}
    unrelated, counts = {}, {}
    for path in ("/api/owner/editorial/session", "/api/editorial/guide-batches/00000000-0000-0000-0000-000000000000/publish-release"):
        ci.edge(path, 404)
    for locale in ci.LOCALES:
        rows = manifest.read_json(ci.edge(f"/api/guides/locales/{locale}", 200))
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
        expected = {("en-GB" if locale == "en" else locale, f"https://lifeinuk.info/{locale}/{section}/{slug}")
                    for locale in ci.LOCALES}
        expected.add(("x-default", f"https://lifeinuk.info/zh-CN/{section}/{slug}"))
        for _, href in expected:
            ci.require((href in urls) == (slug in public_slugs), f"{slug}: loopback sitemap scope mismatch.")
            if slug in public_slugs:
                links = urls[href].findall("{http://www.w3.org/1999/xhtml}link")
                ci.require(len(links) == len(expected) and all(a.get("rel") == "alternate" for a in links)
                           and {(a.get("hreflang"), a.get("href")) for a in links} == expected,
                           f"{slug}: loopback alternate mismatch.")
    return unrelated, counts


def public_variant(slug, locale, source, want, draft, category):
    row = manifest.read_json(ci.edge(f"/api/guides/{slug}/locales/{locale}", 200))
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


def run_release(archive_sha, version, manifest_sha, run_id, attempt, directory):
    archive = directory / "package.zip"
    ci.fetch("packages", archive_sha, version, archive, prefix=PREFIX)
    meta, raw, package = release_manifest.load(archive, manifest_sha)
    require_run(run_id, attempt)
    publish_token = publication_token()
    request = {"manifest": b64encode(raw).decode(), "manifestSha256": manifest_sha,
               "runId": run_id, "attempt": attempt}
    articles = meta["articles"]
    identity = ci.BatchIdentity("unified:" + manifest_sha, POLICY, meta["validFrom"])
    release = ci.Release(PREFIX, "", frozenset(package), identity, manifest_sha)
    states = {slug: read_audit(slug) for slug in package}
    chosen = {s: selected(states[s], s, articles[s], release) for s in package}
    previous = {s: pub for s, (_, pub) in chosen.items() if pub is not None}
    committed = {s for s, (row, _) in chosen.items() if row and row["status"] == "PUBLISHED"}
    before, before_counts = inventory(articles, set(previous))
    for slug, entry in articles.items():
        for locale in ci.LOCALES:
            if slug in committed:
                draft, hashed = package[slug][locale]
                public_variant(slug, locale, previous[slug]["revision"], hashed, draft, entry["category"])
            elif entry["predecessor"] is not None:
                parent = entry["predecessor"]
                public_variant(slug, locale, parent["sourceRevisionId"], parent["contentHashes"][locale], None, entry["category"])
            else:
                ci.edge(f"/api/guides/{slug}/locales/{locale}", 404)
    backup = ci.backup("pre-unified-editorial")
    findings = review_findings(manifest_sha, meta["verifiedOn"])
    must_resume = committed or any(row and articles[s]["adoptDigest"] is None
                                   and any(r["reviewedAt"] for r in states[s]["reviewEvidence"])
                                   for s, (row, _) in chosen.items())
    staged, pending = {}, {}
    import_sha = ci.import_checkpoint(directory, archive_sha, version, release) if must_resume else None
    pinned = ci.load_import_receipt(directory, archive_sha, import_sha, release) if import_sha else None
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
                                    "backup": backup, "batches": staged}, directory, "receipts", prefix=PREFIX)
        import_sha = ci.import_checkpoint(directory, archive_sha, version, release, candidate, read_back=True)
        pinned = ci.load_import_receipt(directory, archive_sha, import_sha, release)
    ci.require(pinned == staged, "Unified staged receipt differs from the immutable checkpoint.")

    service = OwnerSession(8080, secure_cookie=True)
    try:
        if any(pending.values()):
            token = ci.credential("review")
            for slug, locales in pending.items():
                for locale in locales:
                    reviewed = staged[slug]["locales"][locale]["contentHash"]
                    service.request("POST", f"/api/editorial/guide-batches/{staged[slug]['batchId']}/reviews/{locale}",
                                    {"contentHash": reviewed, "passed": True, "findings": findings}, bearer=token)
        for slug, receipt in staged.items():
            batch = {field: receipt[field] for field in ("batchId", "sourceRevisionId", "locales")}
            result = service.request("POST", f"/api/editorial/guide-batches/{receipt['batchId']}/publish-release",
                                     {**request, "batch": batch}, bearer=publish_token)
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
            public_variant(slug, locale, receipt["sourceRevisionId"], hashed, draft, entry["category"])
        result[slug] = {"publicationId": current["id"], "supersededPublicationId": replaced, "actor": current["actor"],
                        "reviewEvidence": state["reviewEvidence"]}
    after, counts = inventory(articles, set(articles))
    ci.require(before == after and all(counts[loc] == before_counts[loc] + len(articles) - len(previous)
                                      for loc in ci.LOCALES), "Unexpected catalogue change during publication.")
    return ci.save_receipt({"runId": run_id, "attempt": attempt, "packageSha256": archive_sha,
                           "packageVersion": version, "manifestSha256": manifest_sha,
                           "importReceiptSha256": import_sha, "backup": backup,
                           "publications": result, "batches": staged, "catalogueCounts": counts},
                          directory, "publications", prefix=PREFIX)


def require_run(run_id, attempt):
    ci.require(re.fullmatch(r"[1-9][0-9]{0,14}", run_id) and re.fullmatch(r"[1-9][0-9]{0,4}", attempt),
               "Invalid GitHub run reference.")


def publication_token():
    value = ci.credential("publish")
    ci.require(re.fullmatch(ci.HEX, value), "Invalid host publication credential.")
    return value


def verify_host():
    ci.host_ready()
    service = OwnerSession(8080, secure_cookie=True)
    try:
        path = "/api/editorial/guide-batches/00000000-0000-0000-0000-000000000000/publish-release"
        # Missing release scope is rejected before the controller can call the transactional service.
        service.request("POST", path, {}, expected=409, bearer=publication_token())
    finally:
        service.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("inputs", nargs="*")
    args = parser.parse_args()
    try:
        if args.verify:
            ci.require(not args.inputs, "Verification takes no release inputs.")
            verify_host()
            print("RESULT verified fixed editorial runner and private publication credential")
            return
        ci.require(len(args.inputs) == 5, "Release requires the pinned archive, manifest and GitHub run reference.")
        verify_host()
        with tempfile.TemporaryDirectory(prefix="lifeinuk-unified-") as tmp:
            receipt = run_release(*args.inputs, Path(tmp))
        print(f"RESULT unified receipt_sha256={receipt}")
    except ci.Refused as problem:
        parser.exit(1, f"Unified editorial release refused: {problem}\n")
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError, ElementTree.ParseError):
        parser.exit(1, "Unified editorial release failed; reconcile with the pinned private checkpoint before retrying.\n")


if __name__ == "__main__":
    main()
