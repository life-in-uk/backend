# Publish reviewed Guides

## Routine publication

1. Review the Guide files, per-Guide `EDITORIAL-MANIFEST.json` files, and a
   release specification under `docs/editorial/releases/` in the same pull request.
   CI verifies the archives and runs the Java reader and quality gate on all variants.
   Once CI passes, merge to `main`. The release specification selects up to twenty whole
   Guides, each with five locales. One release can mix categories, new Guides
   and replacements.
2. Dispatch **Publish reviewed guides** with the
   reviewed `docs/editorial/releases/…` specification path. The prepare job requires
   successful main CI on the exact source commit, validates the reviewed file
   and canonical hashes, builds a deterministic ZIP, and checks the public
   predecessor for each locale. The job summary shows commit, archive and
   manifest hashes, and the exact scope and action for each Guide.
3. Review the summary and approve the GitHub `production` job once. There
   is no routine host login or owner credential entry. The protected job
   uploads the prepared ZIP using a conditional S3 write, pins its version,
   signs its exact identity using the editorial KMS key, and invokes the
   fixed SSM command on the production backend.
4. The runner verifies the signature and archive, validates every destination
   and predecessor, and takes a verified off-instance backup before writing.
   It uses the existing separate draft and review roles. It checkpoints the
   exact staged revision IDs and hashes in a private write-once receipt,
   then reads the checkpoint and its receipt back. The host runner signs
   an independent HMAC attestation of the backup and checkpoint with a
   host-only key. The proof binds the signed capability, batch, source,
   and all five locale revision IDs and hashes.
   Already-reviewed adoption uses the existing review records. New reviews
   record the technical editorial provenance and the manifest digest.
5. For each Guide the application checks both authorizations, the predecessor,
   locale revisions and reviews. It checks expiry after acquiring the database
   locks and again before approval and writes, then publishes
   all five locales in one transaction. The stored actor contains the GitHub
   run ID, attempt and full manifest digest. A Guide's predecessor remains
   in publication history with a `REPLACED` end record.
6. Read the result digest and retrieve
   `editorial/unified/publications/<report-sha256>.json` privately. Compare
   the report's signed claim, archive and import receipt with the approved
   scope. The report includes the off-instance backup reference, publication
   and superseded UUIDs, source and locale revisions, reviewed content
   hashes, review provenance, and per-locale public catalogue counts.
   Confirm backend acceptance before the separate frontend release checks
   public sitemap inclusion, routes, hreflang and the release page list.
   Backend publication checks the backend sitemap through loopback.

Technical editorial validation covers the exact package and its prior
content review. Independent professional and fluent human-language review
have separate provenance. Record any limitations in the PR and retain them
in the editorial handoff. The protected job never asserts that this review
provides professional or language sign-off.

### Specification format

Use a JSON object with `schema: "guide-release-v2"`, the completed
editorial `verifiedOn` date, an explicit `validFrom` UTC instant in
`YYYY-MM-DDTHH:MM:SSZ` form, and `articles` keyed by slug. Each entry
contains exactly `manifestPath`, `manifestSha256`, `predecessor`, and
`adoptDigest`.

- `manifestPath` is a repository-relative path to the exact per-Guide
  `EDITORIAL-MANIFEST.json` under `docs/editorial`. `manifestSha256` hashes
  the reviewed file bytes. Its five entries each pin the locale filename,
  raw file hash and canonical content hash.
- Use `predecessor: null` for a genuinely new slug. For replacements, supply
  `{"sourceRevisionId": …, "contentHashes": {…}}` using the current public
  source UUID and exact five locale hashes. The signed source UUID uniquely
  identifies the predecessor publication because a revision can be
  published only once. The application resolves and checks the open
  publication UUID and all five current locale hashes under the slug locks.
- Use `adoptDigest: null` for ordinary staging. For an already reviewed
  replacement, provide the digest of the exact staged record. This digest
  binds the private batch and source UUIDs, policy, source version and
  validity, the five locale revision UUIDs and content hashes, and each
  review actor, timestamp and result. The release validates the digest
  against the current records and fails closed on changes. A pending unrelated
  batch, missing review, or already-approved batch outside this signed
  release requires reconciliation.

For one-time adoption of the existing F5 drafts, obtain a read-only audit
for the nine exact slugs through the approved operator path. Compare every
staged batch, source, predecessor, locale revision, reviewed hash, review
actor and finding with the approved private F5 packet. Use
`unified_release.read_audit(slug)` and
`release_manifest.adoption_digest(state["batches"][0], state["reviewEvidence"])`
on that validated snapshot. Commit only the resulting opaque digests and
public predecessor pins. The exact F5 source archive and packet remain
private. Use the staged `validFrom` for all nine entries and exclude urgent
dental. Adoption requires a new approved v2 manifest and its own protected
GitHub approval. Any drift in the original records requires owner
reconciliation before dispatch.

### Authorization boundary and rollout

The prepare job has read-only repository and Actions access. The protected
`editorial-unified-job.yml` reusable job derives its identity from GitHub
OIDC. AWS trust matches the immutable repository and owner IDs, exact
reusable job, workflow name, environment and main branch. The reusable job
also checks the calling workflow path before requesting AWS credentials.
The app checks the signed capability against its configured environment
audience. The signer gets only conditional package upload, the pinned
document and instance, command-result polling and exact-key signing. The
runner can read package versions, write and read audit records, and store
verified backups. The runner and its application share a distinct secret
for the attestation. GitHub, KMS and the other editorial service identities
never receive that secret. An operator with root access to the fixed
instance can attest to its state and remains part of the trusted host
boundary.

Before an authorized rollout:

1. Keep `EDITORIAL_CI_ENABLED` off. Verify the existing GitHub
   `production` environment requires the owner, accepts only `main`,
   and disables administrator bypass. The reviewed job and IAM policies
   move routine publication to a new reusable workflow, role ARN and
   document name. Remove the old publication role's GitHub OIDC trust,
   revoke outstanding sessions and remove `AWS_EDITORIAL_PUBLISH_ROLE_ARN`
   before enabling dispatch. Keep legacy recovery on the separate private
   owner/operator path. Inventory other roles for access to the legacy
   document or generic root SSM commands. Shared deployment and manual
   break-glass permissions remain independently approved.
2. Render the per-environment [AWS policies](../infra/aws/render-editorial-unified.py).
   Apply the dedicated asymmetric RSA 2048 signing key policy, exact OIDC
   trust and scoped permissions. Create `LifeInUK-PublishUnifiedGuides`
   as a new SSM command document and verify its sole version is the reviewed
   fixed runner. Dispatch pins the numeric version and SHA-256 reported
   by SSM. IAM scopes the ARN, so **every version under that ARN must stay
   unified-only**. Administer the document separately from the signer and
   never import legacy versions into it. If an unsafe version ever exists,
   revoke that document ARN and move to a new name. Use an SSM Agent
   supporting `ENV_VAR` interpolation. Enable S3 versioning and public
   access blocks and merge the rendered bucket safeguards with any existing
   policy. Ensure lifecycle rules preserve unified packages and receipts
   for the audit retention period.
3. Under `/etc/lifeinuk/editorial-ci/`, install `unified-target.json`
   and `release-runner` as root:root 0600. Generate the latter with
   `openssl rand -hex 32`. Configure the same key in the backend's
   root-only environment as `LIFE_IN_UK_EDITORIAL_RELEASE_RUNNER_KEY`,
   the base64 DER public key as `LIFE_IN_UK_EDITORIAL_RELEASE_PUBLIC_KEY`,
   and the audience as `LIFE_IN_UK_EDITORIAL_RELEASE_AUDIENCE`. Configure
   the backend's public base URL to the same HTTPS origin. The target has
   four fields, for example:

   ```json
   {"account":"919693204623","name":"production","bucket":"lifeinuk-backups-919693204623-eu-west-2","host":"lifeinuk.info"}
   ```

   Set `EDITORIAL_PREFLIGHT_TARGET` at repository scope and the identical
   `EDITORIAL_TARGET` at protected environment scope. The protected job
   checks that this target matches the one shown in the approval preview.
   Set `AWS_EDITORIAL_UNIFIED_ROLE_ARN`, `EDITORIAL_SIGNING_KEY_ARN`,
   `BACKEND_INSTANCE_ID`, `EDITORIAL_SSM_DOCUMENT_VERSION` and
   `EDITORIAL_SSM_DOCUMENT_SHA256` at protected environment scope.
4. Install the reviewed `unified_release.py`, `release_manifest.py`,
   `release_environment.py` and `ci_release.py` with the existing host
   helpers. Install the reviewed backup helper in `deploy/scripts/common.sh`
   through the existing host tool sync. Checksum and archive the current scripts,
   configuration, policy and SSM document before changes. Keep the shared
   release lock and root-only tooling. Deploy the reviewed backend through
   its separate existing approval. This change has no database migration.
   The fixed runner checks the AWS account and bucket owner before accessing
   release objects or backups. It uses the validated target's backup path
   and requires a checksum-confirmed write of both dump and sidecar.
5. Complete the [sandbox authorization rehearsal](EDITORIAL-REHEARSAL.md)
   before enabling production. On production, verify installation, health,
   public route denial, policy scope and catalogue through read-only checks.
   Approval to roll out the machinery is separate from authorization to
   publish any Guide.

### Failure recovery and rollback

- If a run stops after one or more Guides committed, keep its exact archive
  and version. Rerun the failed protected job with fresh owner approval.
  If the Actions artifact has expired, dispatch the same reviewed
  specification and check the rebuilt archive and manifest hashes against
  the original. A possible recovery shown in the preview needs the matching
  private checkpoint and stored machine actor before it is trusted. The
  runner compares staged IDs, hashes and the checkpoint's immutable object
  version. Already committed Guides are verified without publication writes.
  A missing checkpoint after reviews or publication is a stop for owner
  reconciliation. No receipt is reported as successful until every target
  and public API check passes.
- A failed per-Guide transaction rolls back both machine approval and the
  public change for that Guide. Other already committed Guides remain
  published. Inspect history and receipt scope before retrying.
- To roll back bad replacement content, build a fresh reviewed revision
  from the retained last-known-good canonical material. Use current valid
  revision metadata and the current live source and five locale hashes as
  the new predecessor. Approve that exact replacement manifest through the
  same protected workflow. The historical revision cannot be republished.
  For urgent removal use the existing separately approved withdrawal
  procedure with the exact open publication UUID. A database restore
  requires separate authorization and is a last resort.
- To roll back the publisher, first disable dispatch and KMS signing.
  Restore the checksum-verified previous root-only scripts and SSM default
  document under the release lock and restore the previous IAM policies.
  If capability exposure is suspected, remove the backend verification
  key or roll back the application and remove the key configuration.
  Disabling signing alone leaves already signed capabilities valid until
  they expire. Verify health, public catalogue and private route denial
  without invoking publication. Restoring tooling does not undo content.

## Legacy runbooks

The original `LifeInUK-PublishEducationGuides` document and owner
approval API are retained for separately authorized legacy recovery.
Routine GitHub dispatch exposes no legacy mode. If recovery legitimately
needs the legacy runner, the owner must explicitly authorize the exact
operation, package digest, immutable object version, and applicable
manifest or import receipt. A separately authenticated operator uses the
existing private owner session or receives a short-lived maintenance
grant scoped to that legacy document and agreed instance. That grant has
no GitHub OIDC principal or signing permission. Use the original pinned
input and receipt checks and confirm the verified off-instance backup
before proceeding. Revoke the grant and record the operator, command ID
and resulting receipt when finished.

For original Education and Household receipt and package formats, see the
[legacy runbook](https://github.com/life-in-uk/backend/blob/feff5339d3ca1d2fa4f7799227dd96c5f7ff83d6/deploy/PUBLISHING.md).
Its GitHub publication dispatch instructions have been superseded by the
private recovery procedure above. Private draft import remains separate.
