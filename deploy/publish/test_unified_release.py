"""Unified manifest, machine preflight, retry, and permission boundary tests."""

from contextlib import nullcontext
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
from uuid import UUID

import submit_release
import ci_release as ci
import manifest
import preview_release
import release_manifest
import unified_release as release

REPO = Path(__file__).resolve().parents[2]
SLUG = "uk-first-credit-card"
FIXTURE = REPO / "docs/editorial/consumer-credit/drafts" / SLUG
DAY = "2026-11-27"
VALIDITY = DAY + "T00:00:00Z"


class UnifiedReleaseTest(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.editorial = self.root / "docs/editorial"
        self.editorial.mkdir(parents=True)
        shutil.copytree(FIXTURE, self.editorial / SLUG)
        self.review = self.editorial / SLUG / manifest.MANIFEST
        self.spec = self.editorial / "release.json"
        self.spec_data = {"schema": release_manifest.SCHEMA, "verifiedOn": DAY, "validFrom": VALIDITY, "articles": {
            SLUG: {"manifestPath": str(self.review.relative_to(self.root)), "manifestSha256": ci.digest(self.review.read_bytes()),
                   "predecessor": None, "adoptDigest": None},
        }}
        self.spec.write_bytes(ci.encoded(self.spec_data))
        self.archive = self.root / "release.zip"
        self.manifest = release_manifest.build(self.root, self.spec.relative_to(self.root), self.archive)
        self.archive_sha = ci.digest(self.archive.read_bytes())

    def test_travel_guide_uses_the_existing_five_locale_release_archive(self):
        category = "travel-guides"
        slug = "synthetic-travel-guide"
        drafts = self.editorial / slug
        drafts.mkdir()
        fixture = REPO / "src/test/resources/guides/synthetic-evidence-import.json"
        guide = manifest.read_json(fixture.read_bytes())
        guide.update(slug=slug, category=category)
        variants = []
        for locale in ci.LOCALES:
            file = drafts / f"{locale}.json"
            item = {**guide, "title": f"Synthetic travel fixture ({locale})"}
            raw = ci.encoded(item)
            file.write_bytes(raw)
            variants.append({"locale": locale, "path": file.name, "sha256": ci.digest(raw),
                             "contentSha256": ci.digest(manifest.canonical_form(item).encode())})
        reviewed = drafts / manifest.MANIFEST
        reviewed.write_bytes(ci.encoded({"slug": slug, "category": category, "variants": variants}))
        spec = {**self.spec_data, "articles": {
            slug: {"manifestPath": str(reviewed.relative_to(self.root)),
                   "manifestSha256": ci.digest(reviewed.read_bytes()), "predecessor": None, "adoptDigest": None},
        }}
        self.spec.write_bytes(ci.encoded(spec))
        archive = self.root / "travel.zip"
        digest = release_manifest.build(self.root, self.spec, archive)
        approved, _, payloads = release_manifest.load(archive, digest)
        self.assertEqual(approved["articles"][slug]["category"], category)
        self.assertIsNone(approved["articles"][slug]["predecessor"])
        self.assertEqual(set(payloads[slug]), set(ci.LOCALES))

    def test_publisher_categories_match_backend_sitemap_routes(self):
        source = (REPO / "src/main/java/info/lifeinuk/backend/guides/GuideSitemapController.java").read_text()
        pairs = re.findall(r'case "([a-z0-9-]+)" -> "([a-z0-9-]+)";', source)
        self.assertCountEqual(pairs, manifest.DOMAINS.items())

    def test_unified_manifest_rejects_an_unknown_category(self):
        approved, _, _ = release_manifest.load(self.archive, self.manifest)
        approved["articles"][SLUG]["category"] = "unknown-guide-category"
        with self.assertRaisesRegex(ci.Refused, "unsupported release entry"):
            release_manifest.approved_articles(approved)

    def test_prepare_from_reviewed_paths_is_deterministic_and_fails_on_drift(self):
        again = self.root / "second.zip"
        self.assertEqual(release_manifest.build(self.root, self.spec, again), self.manifest)
        self.assertEqual(again.read_bytes(), self.archive.read_bytes())
        (self.editorial / SLUG / "en.json").write_text("{}")
        with self.assertRaisesRegex(ci.Refused, "draft file hash differs"):
            release_manifest.build(self.root, self.spec, self.root / "failed.zip")
        with self.assertRaisesRegex(ci.Refused, "manifest digest differs"):
            release_manifest.load(self.archive, "f" * 64)

    def test_prepare_refuses_path_outside_reviewed_tree(self):
        self.spec_data["articles"][SLUG]["manifestPath"] = "/etc/hosts"
        self.spec.write_bytes(ci.encoded(self.spec_data))
        with self.assertRaisesRegex(ci.Refused, "bounded file under docs/editorial"):
            release_manifest.build(self.root, self.spec, self.root / "failed.zip")

    def test_substituted_manifest_stops_before_backup_or_credentials(self):
        with patch.multiple(ci, fetch=Mock(side_effect=lambda *args, **_: args[3].write_bytes(self.archive.read_bytes())),
                            backup=Mock(), owner_session=Mock(), credential=Mock()):
            with self.assertRaisesRegex(ci.Refused, "manifest digest differs"):
                release.run_release(self.archive_sha, "v1", "f"*64, "123", "1", self.root)
            ci.backup.assert_not_called()
            ci.owner_session.assert_not_called()
            ci.credential.assert_not_called()

    def test_approved_archive_is_checked_before_upload_or_ssm(self):
        env = {"GITHUB_REF": "refs/heads/main", "GITHUB_EVENT_NAME": "workflow_dispatch", "ENABLED": "true",
               "PREPARED_ARCHIVE_SHA": self.archive_sha, "PREPARED_MANIFEST_SHA": self.manifest,
               "GITHUB_RUN_ID": "123", "GITHUB_RUN_ATTEMPT": "2"}
        with patch.object(submit_release, "upload", return_value="v1") as upload, patch.object(
                submit_release.subprocess, "run") as command:
            for changed in ({"PREPARED_ARCHIVE_SHA": "f"*64}, {"PREPARED_MANIFEST_SHA": "f"*64},
                            {"GITHUB_REF": "refs/heads/feature"}, {"ENABLED": "false"}):
                with self.assertRaises(ci.Refused):
                    submit_release.submit(self.archive, env | changed)
            upload.assert_not_called()
            command.assert_not_called()
            submit_release.submit(self.archive, env)
            upload.assert_called_once_with(self.archive, self.archive_sha)
            command.assert_called_once_with(
                ["deploy/ci/ssm-release.sh", "publish", f"packageSha256={self.archive_sha}",
                 "packageVersion=v1", f"manifestSha256={self.manifest}", "runId=123", "attempt=2"], check=True)

    def test_upload_reuses_only_the_already_verified_object(self):
        from base64 import b64encode
        from subprocess import CalledProcessError
        checksum = b64encode(bytes.fromhex(self.archive_sha)).decode()
        with patch.object(submit_release, "aws",
                          side_effect=[CalledProcessError(1, "put"), json.dumps({"VersionId": "v1", "ChecksumSHA256": checksum})]):
            self.assertEqual(submit_release.upload(self.archive, self.archive_sha), "v1")
        with patch.object(submit_release, "aws", return_value=json.dumps({"VersionId": "v1", "ChecksumSHA256": "bad"})):
            with self.assertRaisesRegex(ci.Refused, "checksum differs"):
                submit_release.upload(self.archive, self.archive_sha)

    def test_preview_rejects_changed_public_predecessor(self):
        data, _, _ = release_manifest.load(self.archive, self.manifest)
        data["articles"][SLUG]["predecessor"] = {"sourceRevisionId": str(UUID(int=1)),
                                               "contentHashes": dict.fromkeys(ci.LOCALES, "a"*64)}
        report = self.root / "preview.json"
        report.write_bytes(ci.encoded({"release": data}))
        with patch.object(ci, "edge_response", return_value=(404, b'{}')):
            with self.assertRaisesRegex(ci.Refused, "changed before approval"):
                preview_release.preview(report)

    def test_adoption_rejects_changed_review_or_stale_parent(self):
        data, _, _ = release_manifest.load(self.archive, self.manifest)
        entry = data["articles"][SLUG]
        parent, batch_id, revision_id = (str(UUID(int=i)) for i in (1, 2, 3))
        entry["predecessor"] = {"sourceRevisionId": parent, "contentHashes": dict.fromkeys(ci.LOCALES, "a"*64)}
        batch = {"batchId": batch_id, "sourceRevisionId": revision_id, "policyVersion": "old", "sourceVersion": "old",
                 "validFrom": VALIDITY, "validUntil": None, "status": "READY", "parent": parent}
        reviews = [{"locale": loc, "localeRevisionId": str(UUID(int=10+i)), "contentHash": "a"*64,
                    "reviewer": ci.REVIEW_SERVICE_ACTOR, "reviewedAt": VALIDITY, "reviewResult": "[]"}
                   for i, loc in enumerate(ci.LOCALES)]
        entry["adoptDigest"] = release_manifest.adoption_digest(batch, reviews)
        spec = ci.Release("unified", "", frozenset({SLUG}), ci.BatchIdentity("unified:"+self.manifest, release.POLICY, VALIDITY),
                          self.manifest)
        state = {"batches": [batch], "reviewEvidence": reviews, "history": [{"revision": parent, "endedAt": None}],
                 "revisions": [{"id": revision_id, "parent": parent, "hash": entry["variants"]["zh-CN"]["contentSha256"]}],
                 "pointers": {loc: {"contentHash": "a"*64, "sourceRevisionId": parent} for loc in ci.LOCALES}}
        self.assertEqual(release.selected(state, SLUG, entry, spec)[0], batch)
        changed = deepcopy(state)
        changed["reviewEvidence"][0]["reviewResult"] = '[{"changed":true}]'
        with self.assertRaisesRegex(ci.Refused, "adoption fingerprint differs"):
            release.selected(changed, SLUG, entry, spec)
        changed = deepcopy(state)
        changed["pointers"]["en"]["contentHash"] = "b"*64
        with self.assertRaisesRegex(ci.Refused, "pinned predecessor changed"):
            release.selected(changed, SLUG, entry, spec)

    def test_protected_ssm_has_only_fixed_publication_and_verification(self):
        job = (REPO / ".github/workflows/editorial-unified-job.yml").read_text()
        prepare, publish = job.split("\n  publish:\n")
        self.assertNotIn("id-token: write", prepare)
        self.assertNotIn("submit_release.py", prepare)
        self.assertIn("environment: production", publish)
        self.assertIn('test "$GITHUB_WORKFLOW_REF"', publish)
        self.assertIn("SSM_DOCUMENT_SHA256", publish)
        doc = (REPO / "infra/aws/ssm-editorial-unified.yml").read_text()
        self.assertIn('allowedValues: [publish, verify]', doc)
        self.assertIn('interpolationType: ENV_VAR', doc)
        self.assertIn("/run/lock/lifeinuk-release.lock", doc)
        self.assertIn("/opt/lifeinuk/editorial-ci/unified_release.py", doc)
        self.assertNotIn("{{", doc)
        for legacy in ("publish-household", "release-manifest", "ci_release.py", "approval"):
            self.assertNotIn(legacy, doc)
        legacy = (REPO / "infra/aws/ssm-editorial-publish.yml").read_text()
        self.assertNotIn("unified", legacy)
        self.assertIn("release-manifest", legacy)
        bucket = json.loads((REPO / "infra/aws/editorial-unified-bucket-policy.json").read_text())
        self.assertIn("s3:DeleteObjectVersion", bucket["Statement"][1]["Action"])

    def test_credential_probe_only_requests_rejection_of_an_empty_scope(self):
        client = Mock()
        with patch.object(ci, "host_ready") as ready, patch.object(release, "publication_token", return_value="t"), patch.object(
                release, "OwnerSession", return_value=client):
            release.verify_host()
        ready.assert_called_once()
        client.request.assert_called_once_with(
            "POST", "/api/editorial/guide-batches/00000000-0000-0000-0000-000000000000/publish-release", {},
            expected=409, bearer="t")

    def test_invalid_backup_or_checkpoint_prevents_publication(self):
        client = Mock()
        staged = {"batchId": str(UUID(int=9))}
        for fails in ("backup", "import_checkpoint", "load_import_receipt"):
            methods = {
                "fetch": Mock(side_effect=lambda *args, **_: args[3].write_bytes(self.archive.read_bytes())),
                "backup": Mock(return_value={}), "owner_session": Mock(),
                "edge": Mock(), "save_receipt": Mock(return_value="a"*64),
                "import_checkpoint": Mock(return_value="a"*64),
                "load_import_receipt": Mock(return_value={SLUG: staged}), "credential": Mock(),
            }
            methods["owner_session"].return_value = nullcontext()
            methods[fails].side_effect = ci.Refused("missing verified prerequisite")
            with self.subTest(fails=fails), patch.multiple(ci, **methods), patch.multiple(
                    release, publication_token=Mock(return_value="a"*64), read_audit=Mock(),
                    selected=Mock(return_value=(None, None)), inventory=Mock(return_value=({}, {})),
                    stage_one=Mock(return_value=({}, staged)), review_jobs=Mock(return_value=[]),
                    OwnerSession=Mock(return_value=client)):
                with self.assertRaisesRegex(ci.Refused, "missing verified prerequisite"):
                    release.run_release(self.archive_sha, "v1", self.manifest, "123", "1", self.root)
            client.request.assert_not_called()
            methods["credential"].assert_not_called()
