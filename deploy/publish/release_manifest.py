"""Build and validate the deterministic mixed-category editorial release archive."""

import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import stat
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import manifest
from promote import LOCALES, canonical_form, require, utc
from ci_release import digest, encoded, uuid

SCHEMA = "guide-release-v2"


def scope(data):
    require(set(data) == {"schema", "verifiedOn", "validFrom", "articles"} and data["schema"] == SCHEMA,
            "Unexpected unified release schema.")
    manifest.review_date(data["verifiedOn"])
    require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", data["validFrom"])
            and datetime.fromisoformat(data["validFrom"]) <= datetime.now(timezone.utc), "Invalid release validity start.")
    articles = data["articles"]
    require(isinstance(articles, dict) and 0 < len(articles) <= manifest.MAX_GUIDES
            and all(manifest.valid_slug(s) for s in articles), "Unexpected release scope.")
    return articles


def approved_articles(data):
    articles = scope(data)
    for slug, entry in articles.items():
        require(set(entry) == {"category", "predecessor", "adoptDigest", "variants"}
                and entry["category"] in manifest.DOMAINS, f"{slug}: unsupported release entry.")
        parent = entry["predecessor"]
        adoption = entry["adoptDigest"]
        if parent is not None:
            require(set(parent) == {"sourceRevisionId", "contentHashes"} and uuid(parent["sourceRevisionId"])
                    and set(parent["contentHashes"]) == set(LOCALES)
                    and all(re.fullmatch(manifest.HEX, h) for h in parent["contentHashes"].values()),
                    f"{slug}: invalid pinned predecessor.")
        require(adoption is None or (parent is not None and re.fullmatch(manifest.HEX, adoption)),
                f"{slug}: invalid staged adoption digest.")
        require(set(entry["variants"]) == set(LOCALES), f"{slug}: release needs five locales.")
        for record in entry["variants"].values():
            require(set(record) == {"fileSha256", "contentSha256"}
                    and all(re.fullmatch(manifest.HEX, h) for h in record.values()), f"{slug}: invalid locale hashes.")
    return articles


def guide(raw, slug, entry, locale):
    metadata = entry["variants"][locale]
    require(digest(raw) == metadata["fileSha256"], f"{slug}/{locale}: draft file hash differs.")
    item = manifest.read_json(raw)
    hashed = digest(canonical_form(item).encode())
    require(item["slug"] == slug and item["category"] == entry["category"] and item["status"] == "DRAFT"
            and item["publishedAt"] is None and item.get("evidence") is not None
            and hashed == metadata["contentSha256"], f"{slug}/{locale}: canonical draft or hash differs.")
    return item, hashed


def load(path, manifest_sha):
    require(path.stat().st_size <= manifest.MAX_BYTES, "Unified archive exceeds size limit.")
    with ZipFile(path) as zipped:
        infos = zipped.infolist()
        require(len(infos) <= 1 + manifest.MAX_GUIDES * len(LOCALES)
                and sum(item.file_size for item in infos) <= manifest.MAX_BYTES
                and all(not item.is_dir() and stat.S_IFMT(item.external_attr >> 16) in (0, stat.S_IFREG) for item in infos),
                "Unexpected unified archive members.")
        raw = zipped.read(manifest.MANIFEST)
        require(digest(raw) == manifest_sha, "Unified manifest digest differs from approval.")
        data = manifest.read_json(raw)
        articles = approved_articles(data)
        paths = [f"guides/{slug}/{locale}.json" for slug in articles for locale in LOCALES]
        require(sorted(zipped.namelist()) == sorted([manifest.MANIFEST, *paths]), "Unified archive scope differs.")
        package = {slug: {locale: guide(zipped.read(f"guides/{slug}/{locale}.json"), slug, entry, locale)
                          for locale in LOCALES} for slug, entry in articles.items()}
    return data, raw, package


def build(repo, spec_path, output):
    editorial = repo.resolve() / "docs/editorial"

    def read_relative(path):
        target = (repo / path).resolve()
        require(target.is_relative_to(editorial) and target.is_file() and target.stat().st_size <= manifest.MAX_BYTES,
                "Release file must be a bounded file under docs/editorial.")
        return target, target.read_bytes()

    _, raw = read_relative(spec_path)
    spec = manifest.read_json(raw)
    files, articles = {}, {}
    for slug, entry in scope(spec).items():
        require(set(entry) == {"manifestPath", "manifestSha256", "predecessor", "adoptDigest"},
                f"{slug}: unexpected source manifest reference.")
        path, reviewed = read_relative(entry["manifestPath"])
        require(path.name == manifest.MANIFEST and digest(reviewed) == entry["manifestSha256"],
                f"{slug}: reviewed source manifest digest differs.")
        original = manifest.read_json(reviewed)
        records = {row["locale"]: row for row in original["variants"]}
        require(original["slug"] == slug and len(records) == len(original["variants"]) == len(LOCALES)
                and set(records) == set(LOCALES), f"{slug}: invalid reviewed source manifest.")
        articles[slug] = {"category": original["category"], "predecessor": entry["predecessor"],
                          "adoptDigest": entry["adoptDigest"],
                          "variants": {locale: {"fileSha256": row["sha256"], "contentSha256": row["contentSha256"]}
                                       for locale, row in records.items()}}
        for locale, row in records.items():
            require(row["path"] == f"{locale}.json", f"{slug}: reviewed file must be a direct locale JSON.")
            _, value = read_relative(path.parent / row["path"])
            guide(value, slug, articles[slug], locale)
            files[f"guides/{slug}/{locale}.json"] = value
    data = {**spec, "articles": articles}
    approved_articles(data)
    files[manifest.MANIFEST] = encoded(data)
    require(sum(len(value) for value in files.values()) <= manifest.MAX_BYTES, "Unified archive exceeds size limit.")
    with output.open("xb") as out, ZipFile(out, "w") as zipped:
        for name, raw in sorted(files.items()):
            zipped.writestr(ZipInfo(name), raw, compress_type=ZIP_DEFLATED)
    return digest(files[manifest.MANIFEST])


def adoption_digest(batch, locales):
    lines = ["guide-release-adoption-v1", batch["batchId"], batch["sourceRevisionId"], batch["policyVersion"],
             batch["sourceVersion"], utc(batch["validFrom"]), utc(batch["validUntil"]) or ""]
    for row in sorted(locales, key=lambda item: item["locale"]):
        lines.append(":".join([row["locale"], row["localeRevisionId"], row["contentHash"], row["reviewer"],
                               utc(row["reviewedAt"]), digest(row["reviewResult"].encode())]))
    return digest("\n".join(lines).encode())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("spec", type=Path, nargs="?")
    parser.add_argument("archive", type=Path, nargs="?")
    parser.add_argument("--check-releases", type=Path, metavar="OUTPUT_DIRECTORY")
    args = parser.parse_args()
    root = Path.cwd()
    if args.check_releases is not None:
        require(args.spec is None and args.archive is None, "Choose one release preparation mode.")
        args.check_releases.mkdir(parents=True, exist_ok=True)
        for spec in sorted((root / "docs/editorial/releases").rglob("*.json")):
            name = digest(str(spec.relative_to(root)).encode())
            archive = args.check_releases / (name + ".zip")
            load(archive, build(root, spec, archive))
            print(f"Verified release manifest and draft hashes for {spec.relative_to(root)}")
        return
    require(args.spec is not None and args.archive is not None, "A release specification and archive are required.")
    require((root / args.spec).resolve().is_relative_to(root / "docs/editorial/releases"),
            "Choose a reviewed specification under docs/editorial/releases.")
    want = build(root, args.spec, args.archive)
    data, _, _ = load(args.archive, want)
    print(encoded({"packageSha256": digest(args.archive.read_bytes()), "manifestSha256": want, "release": data}).decode(),
          end="")


if __name__ == "__main__":
    main()
