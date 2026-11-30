"""Unified manifest, machine preflight, retry, and permission boundary tests."""

from copy import deepcopy
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
from uuid import UUID

import authorize_release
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

    def test_no_backup_or_draft_session_without_exact_machine_authority(self):
        fake_claim = {"packageSha256": self.archive_sha, "packageVersion": "different", "manifestSha256": self.manifest}
        client = Mock()
        client.request.return_value = fake_claim
        with patch.object(release, "OwnerSession", return_value=client), patch.multiple(
                ci, fetch=Mock(side_effect=lambda *args, **_: args[3].write_bytes(self.archive.read_bytes())),
                backup=Mock(), owner_session=Mock()):
            with self.assertRaisesRegex(ci.Refused, "does not match the immutable SSM inputs"):
                release.run_release(self.archive_sha, "v1", self.manifest, "token", self.root)
            ci.backup.assert_not_called()
            ci.owner_session.assert_not_called()
            self.assertEqual(client.request.call_args.args[:2], ("POST", "/api/editorial/guide-batches/release/validate"))

    def test_upload_reuses_only_the_already_verified_object(self):
        from base64 import b64encode
        from subprocess import CalledProcessError
        checksum = b64encode(bytes.fromhex(self.archive_sha)).decode()
        with patch.object(authorize_release, "aws",
                          side_effect=[CalledProcessError(1, "put"), json.dumps({"VersionId": "v1", "ChecksumSHA256": checksum})]):
            self.assertEqual(authorize_release.upload(self.archive, self.archive_sha), "v1")
        with patch.object(authorize_release, "aws", return_value=json.dumps({"VersionId": "v1", "ChecksumSHA256": "bad"})):
            with self.assertRaisesRegex(ci.Refused, "checksum differs"):
                authorize_release.upload(self.archive, self.archive_sha)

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

    def test_protected_signing_and_ssm_are_fixed_and_scoped(self):
        job = (REPO / ".github/workflows/editorial-publish-job.yml").read_text()
        prepare, publish = job.split("\n  publish:\n")
        self.assertNotIn("id-token: write", prepare)
        self.assertNotIn("authorize_release.py", prepare)
        self.assertIn("environment: production", publish)
        doc = (REPO / "infra/aws/ssm-editorial-publish.yml").read_text()
        self.assertIn('test -n "${SSM_authorization:-}"', doc)
        self.assertIn("/run/lock/lifeinuk-release.lock", doc)
        self.assertIn("/opt/lifeinuk/editorial-ci/unified_release.py", doc)
        policy = json.loads((REPO / "infra/aws/editorial-publish-policy.json").read_text())["Statement"]
        signer = next(p for p in policy if p["Action"] == "kms:Sign")
        self.assertNotIn("*", signer["Resource"])
        self.assertEqual(signer["Condition"]["StringEquals"]["kms:MessageType"], "RAW")
        writer = next(p for p in policy if p["Action"] == "s3:PutObject")
        self.assertTrue(writer["Resource"].endswith("/editorial/unified/packages/*"))
        self.assertEqual(writer["Condition"], {"StringEquals": {"s3:if-none-match": "*"}})
