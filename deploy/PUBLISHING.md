# Publish reviewed Guides

## Routine publication

After the [one-time publisher transition](../docs/publisher-lifecycle.md), keep the same
review → green CI → merge → **Publish reviewed guides** → production approval flow.
Content-only work needs no installation. For changed publisher code, use **Deploy
production** with the green main commit first. Check the expected image and publisher
digest in its summary. A mismatch stops before Python reads any publication credential.
Retry an interrupted deployment with the same inputs. Never edit the seven live files.


1. Review the exact Guide files, per-Guide `EDITORIAL-MANIFEST.json` files, and
   release specification under `docs/editorial/releases/` in a pull request.
   CI checks the archive and runs the Java reader and quality gate on the
   reviewed content. Merge after those checks pass. A release can contain up to
   twenty Guides, each with all five locales. New Guides and replacements can
   share a release.
2. Dispatch **Publish reviewed guides** on `main` with `mode=publish` and the
   release specification path. Preparation requires successful main push CI
   on the exact commit. It computes the deterministic archive and manifest
   digests, checks public predecessor pins, and previews the slugs, modes and
   digests. It has no AWS credentials.
3. Compare the preview with the reviewed PR and approve the protected
   `production` deployment once. The protected job uploads the prepared ZIP
   with a conditional S3 write, verifies its SHA-256 and immutable version,
   and calls the pinned fixed SSM document on the backend instance.
4. The runner verifies the ZIP, manifest, draft hashes and public predecessor
   pins under the shared host release lock. It takes a checksum-verified
   off-instance backup before writing. It uses the existing draft and review
   identities to prepare missing batches, stores and reads back the immutable
   checkpoint, and sends the exact source and locale IDs and hashes to the
   backend using the dedicated host publication token. The backend checks
   the manifest, batch identity, exact review hashes and locked predecessor
   before committing each Guide and all five locales in one transaction.
5. Fetch `editorial/unified/publications/<receipt-sha256>.json` from the private
   bucket and verify the printed digest against its bytes. Compare the archive
   hash and version, manifest digest, run and attempt, backup, import receipt,
   batch and revision IDs, review evidence, publication IDs and catalogue counts.
   Backend acceptance verifies committed records, public API content and
   catalogue counts, and the backend's loopback sitemap. The separate frontend
   release verifies the public sitemap, routes and hreflang on the public edge.

Record technical editorial validation separately from independent professional
or fluent human-language review. Preserve any outstanding review limitations in
the PR and handoff. Existing staged review evidence retains its original
provenance. Automated review records for ordinary staging describe the
reviewed manifest and technical validation.

### Release specification

Use schema `guide-release-v2`, a `verifiedOn` date, `validFrom` as a UTC
timestamp with second precision, and `articles` keyed by slug. Each entry has
`manifestPath` (the per-Guide manifest under `docs/editorial`),
`manifestSha256` (the raw per-Guide manifest digest), `predecessor`, and
`adoptDigest`. The per-Guide manifest pins each locale filename, raw file
hash and canonical `guide-content-v1` hash.

- A new Guide uses `predecessor: null` and `adoptDigest: null`. A replacement
  pins its current source UUID and all five published locale hashes in
  `predecessor: {"sourceRevisionId": …, "contentHashes": {…}}`. Use
  `adoptDigest: null` to create a fresh batch.
- For an already staged replacement, use the adoption digest. It binds the
  batch and source UUIDs, policy, validity, the five locale revision UUIDs
  and content hashes, and each review actor, timestamp and result. Any drift
  or an unrelated pending batch requires reconciliation.
- For F5, audit the exact nine staged batches through the approved read-only
  operator path. Compare the predecessor, source and all 45 locale and review
  records with the private handoff. Compute
  `release_manifest.adoption_digest(state["batches"][0], state["reviewEvidence"])`
  using the validated snapshot from `unified_release.read_audit(slug)`. Use
  the staged validity timestamp. Keep the original staged batches and
  reviews, exclude urgent dental, and keep the Money package separate.
  Retain the outstanding independent professional and fluent human-language
  review limitation.

## Trust and rollout

GitHub's protected production job and the fixed host are the publication
authority. Keep required owner review, main-only deployments, and administrator
bypass disabled. The OIDC policy identifies the repository and protected
reusable workflow. The routine role may submit only the named SSM document
to the named instance and use the unified S3 package prefix. The app accepts
a distinct host-only publication token at one loopback write route. The token
has no draft, review, owner-session or legacy publication permission. Keep it
outside GitHub and AWS command parameters. A holder of that token with
loopback access could bypass runner-side backup and checkpoint checks, so
treat the production host and its secret files as privileged. Regional
`ssm:GetCommandInvocation` can read other known invocation results. Keep
command output free of credentials and sensitive payloads.

These are steps for a separately authorized rollout.

For initial provisioning only, complete the [controller setup](../docs/publisher-lifecycle.md) before enabling dispatch.

1. Disable `EDITORIAL_CI_ENABLED` and cancel pending old publication runs.
   Archive the current role trust and policies, bucket policy and installed
   files. Retain checksum-verified local copies with root-only access.
2. Install the reviewed `unified_release.py`, `release_manifest.py` and
   `ci_release.py` alongside the existing helpers under
   `/opt/lifeinuk/editorial-ci/`. Use the shared release lock. Checksum the
   installed sources against the approved commit, with root-only write access.
   Generate one 32-byte random hex token. Put it in
   `/etc/lifeinuk/editorial-ci/publish` as root:root 0600 and in the root-only
   backend environment as `LIFE_IN_UK_EDITORIAL_PUBLICATION_TOKEN`. Use the
   existing protected backend deployment for the API change. There is no
   database migration.
3. Create `LifeInUK-PublishUnifiedGuides` under the new document name from
   [the fixed command](../infra/aws/ssm-editorial-unified.yml). Confirm its
   sole version and set `EDITORIAL_SSM_DOCUMENT_VERSION` and
   `EDITORIAL_SSM_DOCUMENT_SHA256` in the protected environment from SSM's
   response. Use an SSM Agent with `ENV_VAR` interpolation support. IAM
   scopes the document ARN, including all versions. Keep the document
   limited to fixed publication and read-only verification in every
   version. If an unsafe version ever exists, revoke access to that ARN
   and replace it with a fresh document name.
4. Revoke outstanding sessions on the existing routine publication role and
   replace its trust and permissions with the reviewed
   [trust](../infra/aws/editorial-publish-trust.json) and
   [policy](../infra/aws/editorial-publish-policy.json). Verify the old
   reusable job, legacy document ARN, generic shell, and other instances are
   outside its effective permissions. Update the existing instance role
   with the [editorial I/O policy](../infra/aws/instance-role-editorial-io.json).
   Merge the [unified bucket safeguards](../infra/aws/editorial-unified-bucket-policy.json)
   into the existing private S3 bucket policy. Check versioning, public access
   blocks and that lifecycle rules preserve unified inputs and receipts for
   the audit retention period. Keep import and emergency permissions separate.
5. With publication still disabled, dispatch the same workflow on main with
   `mode=verify` and a blank specification. Check that it waits for the owner
   and has no authenticated AWS request before approval. Once separately
   authorized, approve the verification run. It uses the actual OIDC role,
   pinned SSM document and instance under the release lock. It checks health,
   loopback binding and the host-only bearer, using an empty manifest that is
   rejected before the backend can write. Expect
   `RESULT verified fixed editorial runner and private publication credential`.
   Compare the GitHub run with CloudTrail STS and SSM records and verify the
   public content counts and history. Check the scope of denied AWS resources
   by inspecting effective trust and IAM, or IAM simulation. Keep live commands
   against unauthorized documents and instances out of this verification.
   Confirm the editorial paths are blocked at the public edge. Enable dispatch
   only after acceptance. No additional AWS account is required.

## Retry, content rollback and installation rollback

- After interruption, determine which Guides committed from the checkpoint,
  publication history and public API. Retry the identical archive, version
  and manifest with fresh protected approval. If the GitHub artifact expired,
  rebuild from the same reviewed specification and compare the hashes. Already
  committed Guides are verified and reused. All remaining targets must pass
  verification before the runner reports a successful receipt. A missing
  checkpoint after review, stale predecessor or mismatched content requires
  reconciliation. The transaction for a failing Guide rolls back its approval,
  projection and locale pointer updates together.
- To restore prior content, prepare a fresh revision using the retained
  last-known-good content, pin the currently live source and hashes, and
  publish through the same protected workflow. Verify all five locales and
  prior history. A broader database restore is a separately authorized
  recovery measure using the checksum-verified off-instance backup.
- For complete decommissioning only, disable dispatch, cancel queued runs, and
  remove the unified SSM grant and revoke outstanding workflow sessions.
  Acquire the shared release lock. Verify the saved file checksums, restore
  each previous file with its recorded permissions using a same-directory
  temporary file and atomic rename, and restore the prior approved backend
  image and configuration through the protected deployment procedure. Remove
  the host publication token from both locations. Verify health, loopback
  and public counts. Keep legacy routine dispatch disabled. Tool rollback
  leaves existing content history intact.
- The legacy recovery document and private owner approval API remain
  available to a separately authorized operator for exact emergency scope.
  The routine GitHub publisher cannot call the legacy document. Use the
  [legacy package and recovery reference](https://github.com/life-in-uk/backend/blob/feff5339d3ca1d2fa4f7799227dd96c5f7ff83d6/deploy/PUBLISHING.md)
  for original receipt formats and recovery details. Private import stays
  separate.
