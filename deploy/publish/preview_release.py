"""Render a reviewed manifest preview and check the public predecessor pins before approval."""

from pathlib import Path
import os
import sys

import ci_release as ci
import manifest
import release_manifest
from release_environment import Target


def preview(path, target):
    report = manifest.read_json(path.read_bytes())
    data = report["release"]
    articles = release_manifest.approved_articles(data)
    recovery = set()
    for slug, entry in articles.items():
        parent = entry["predecessor"]
        observations = set()
        for locale in ci.LOCALES:
            status, body = ci.edge_response(f"/api/guides/{slug}/locales/{locale}", {200, 404}, host=target.host)
            if status == 404 and parent is None:
                observations.add(("absent", None))
                continue
            row = manifest.read_json(body)
            ci.require(status == 200 and row["locale"] == locale and row["guide"]["slug"] == slug
                       and row["guide"]["category"] == entry["category"],
                       f"{slug}/{locale}: public predecessor changed before approval.")
            source = ci.uuid(row["sourceRevisionId"])
            hashed = row["contentHash"]
            if parent is not None and source == parent["sourceRevisionId"] and hashed == parent["contentHashes"][locale]:
                observations.add(("predecessor", source))
            elif hashed == entry["variants"][locale]["contentSha256"]:
                observations.add(("recovery", source))
            else:
                raise ci.Refused(f"{slug}/{locale}: public predecessor changed before approval.")
        ci.require(len(observations) == 1, f"{slug}: mixed public revision across locales.")
        if next(iter(observations))[0] == "recovery":
            recovery.add(slug)
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as outputs:
        print(f"target_sha={ci.digest(ci.encoded(target.__dict__))}", file=outputs)
        print(f"archive_sha={report['packageSha256']}", file=outputs)
        print(f"manifest_sha={report['manifestSha256']}", file=outputs)
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as summary:
        print("## Editorial release ready for protected approval\n", file=summary)
        print(f"- Target `{target.name}` in account `{target.account}` at `{target.origin}`", file=summary)
        print(f"- Source commit `{os.environ['GITHUB_SHA']}`", file=summary)
        print(f"- Manifest SHA-256 `{report['manifestSha256']}`", file=summary)
        print(f"- Archive SHA-256 `{report['packageSha256']}`", file=summary)
        for slug, entry in articles.items():
            mode = "new" if entry["predecessor"] is None else "replace"
            adoption = " with pinned staged reviews" if entry["adoptDigest"] else ""
            recovery_note = " (verify matching committed receipt on the host)" if slug in recovery else ""
            print(f"- `{slug}` {mode} in five languages{adoption}{recovery_note}", file=summary)
        print("\nApproval covers the exact scope above. Independent professional and fluent human-language review "
              "remain separate from technical editorial validation.", file=summary)


if __name__ == "__main__":
    preview(Path(sys.argv[1]), Target.workflow())
