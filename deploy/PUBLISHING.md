# Publish reviewed Guides

## Routine publication

1. Review the Guide files, per-Guide `EDITORIAL-MANIFEST.json` files, and a
   release specification under `docs/editorial/releases/` in the same pull request.
   CI verifies the archives and runs the Java reader and quality gate on all variants.
   Once CI passes, merge to `main`. The release specification selects up to twenty whole
   Guides, each with five locales. One release can mix categories, new Guides
   and replacements.
2. Dispatch **Publish reviewed guides** with `release=unified` and the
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
   exact staged revision IDs and hashes in a private write-once receipt.
   Already-reviewed adoption uses the existing review records. New reviews
   record the technical editorial provenance and the manifest digest.
5. For each Guide the application checks the signed manifest, predecessor,
   locale revisions and reviews, then records machine approval and publishes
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

The prepare job has read-only repository and Actions access. It has no
OIDC or AWS capability. Only the protected reusable publication job on
`refs/heads/main` can assume the existing exact GitHub OIDC role and sign
a release. Use a dedicated AWS KMS asymmetric RSA 2048 signing key in
`eu-west-2`. The key policy must restrict signing to the editorial
publication role and limit that role to `kms:Sign` on the key ARN with
`RAW` and `RSASSA_PKCS1_V1_5_SHA_256`. Key administration remains with the
owner's AWS administration role. The instance role and other CI roles get
no signing permission. The application receives the base64 DER public key
only. The signed capability binds the manifest, archive and S3 version,
source commit, run identity and expiry. The application's new routes stay
behind the existing private editorial path and reject legacy bearer tokens
as authorization for this operation. The machine uses no owner password.

Before an authorized rollout:

1. Keep `EDITORIAL_CI_ENABLED` disabled. Verify the GitHub protection
   requires the owner, allows `main` only, and disables administrator
   bypass. Keep `EDITORIAL_LEGACY_RESUME_ENABLED` unset or false. The older
   workflows remain available only during explicitly authorized incident or
   legacy recovery.
2. Provision the signing key and apply the reviewed IAM templates after
   substituting the exact key ARN. Permit the signer to conditionally
   create and head only `editorial/unified/packages/*`, and the instance
   to read immutable package versions and conditionally create private
   unified receipts. Keep bucket versioning, public access blocks, and
   the existing trusted OIDC subject and workflow conditions. Restrict SSM
   to the existing named document and instance. Archive the previous IAM,
   SSM and host settings for rollback.
3. Install the reviewed `unified_release.py`, `release_manifest.py` and
   required `ci_release.py` alongside the existing helpers. Take and
   verify a checksum backup of the previous installed scripts and document.
   Keep the root-only directory and shared release lock. Update the default
   version of the existing publication SSM document. Set the environment
   variable `EDITORIAL_SIGNING_KEY_ARN` in the protected GitHub environment
   and `LIFE_IN_UK_EDITORIAL_RELEASE_PUBLIC_KEY` to the matching public key
   in backend configuration. Deploy the reviewed backend application through
   its separate existing approval. The change has no database migration.
4. In a non-production environment, verify the real cloud permission fences
   and signed SSM path using a dedicated test key and role. Confirm the
   protected job alone can sign, the configured key and artifact match,
   invalid or expired claims fail, private editorial paths return 404 at the
   public edge, and receipt creation is write-once. On production, verify
   only the read-only installation checks before enabling dispatch. Any
   approval to roll out is separate from approval to publish F5 or Money.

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

The legacy `release=manifest` path is for explicitly authorized recovery.
Routine publication uses the unified workflow above. One package can contain one or more new slugs within one category. Each
slug requires zh-CN, zh-TW, en, ur and hi. The backend still chooses the category's
existing editorial checklist. The owner must approve the exact package in the
protected GitHub `production` environment.

## Normal release

1. Complete editorial and language review against the existing Guide checklist.
   Copy only the reviewed DRAFT JSON files to a private local directory as
   `guides/<slug>/<locale>.json`. Preserve their bytes and compare them with the
   source handoff hashes. The Simplified Chinese file is the source revision.
   Leave `publishedAt` null. Keep this ZIP and its report private.
2. Pack and dry-run the approved scope using the reviewed backend checkout.
   Repeat `--slug` for each target. The packer checks the draft identities and
   writes `EDITORIAL-MANIFEST.json` in the ZIP. The manifest declares the
   category, review date, slugs, all locales, file SHA-256 and canonical
   `guide-content-v1` SHA-256. Save the manifest SHA-256 and the archive SHA-256
   from the dry-run report and check the listed scope.

   ```bash
   python3 -B deploy/publish/manifest.py pack <private-dir> <archive.zip> \
     --category money --verified-on YYYY-MM-DD --slug <reviewed-slug>
   python3 -B deploy/publish/manifest.py check <archive.zip> <manifest-sha256>
   ```

3. Require successful CI for the workflow revision. Use the existing release
   operator identity to upload the archive to the existing **private,
   versioned** bucket. The key is
   `editorial/household/packages/<archive-sha256>.zip`. Save the returned
   S3 object version ID with the dry-run report. The path retains the existing
   access policy and supports every manifest category.
4. Dispatch **Publish reviewed guides** with `release=manifest`,
   `package_sha256`, `package_version` and `manifest_sha256`. The old receipt
   and date inputs apply to legacy runs. Compare all three values in the GitHub
   summary to the local report and uploaded object version. **One GitHub
   Production approval authorizes both private staging and public publication
   of that exact reviewed scope.** The preview job gets no AWS permissions.
5. The fixed host command checks the S3 version, ZIP and manifest digests,
   draft files and canonical hashes before opening an editorial session. It
   checks for conflicting Guide, revision or batch rows, takes a verified
   off-instance backup, stages through the draft API, verifies all revision IDs
   and hashes, and confirms the drafts are private. It stores the immutable
   import receipt and a package-bound checkpoint, takes a second verified
   backup, then records the owner-authorized review and publishes through the
   authenticated APIs. Each Guide's five locales publish atomically.
6. Save the final private report digest printed by the workflow. Read
   `editorial/household/publications/<report-sha256>.json` for the manifest and
   package digests, backup reference, import receipt, publication UUIDs,
   source and locale revision IDs, hashes and per-locale public API catalogue
   counts. The runner verifies committed revision history and locale pointers,
   public API content and listings, and the backend's loopback sitemap and
   hreflang entries. It also compares unrelated public listing metadata and
   loopback sitemap URLs before and after publication.
7. After backend acceptance, use the separate frontend Production release.
   The frontend owns the public sitemap and release page list. Verify both
   against the new frontend release's canonical URLs, including the new Guides
   and their hreflang entries, and check the public detail and hub routes in
   each locale. The editorial workflow performs no application deployment or
   database migration.

## Recovery

- After an interruption, retry with the same archive hash, S3 version and
  manifest hash, with a fresh Production approval. The runner reuses exact
  private batches and skips already published Guides only if their open
  publication, review findings, date and hashes match the immutable import
  receipt and approved release. If publication committed before a verification
  or report write failed, the retry verifies the committed release before
  saving its report. The report's backup reference is from the verification
  attempt that produced the report. A missing checkpoint after review,
  foreign revision, mismatched package or withdrawn publication stops the
  run for owner reconciliation.
- For an authorized withdrawal, use the existing backend owner command
  `--guide-withdraw=<slug> --expect-current=<publication UUID> --reason=<reason>`.
  Use the exact current UUID printed for each completed publication or recorded
  in the private report. Verify the Guide and locale APIs return 404 and
  the sitemap excludes the withdrawn URLs. Run the ordinary frontend release
  to remove its static pages. Withdrawal preserves audit history and prevents
  replay of the original manifest. This workflow handles new slugs; replacement
  revisions use the existing owner revision and publication process.
- If a batch stops partway, each already published Guide remains public.
  Resume the exact release or withdraw those publications individually after
  owner approval. The verified backups are available for separately authorized
  database recovery as a last resort. See the [backend runbook](RUNBOOK.md).

## One-time rollout on the existing installation

1. Keep editorial dispatch disabled while installing. Require owner review of
   the code and confirm that GitHub `production` is main-only, requires owner
   review and disables administrator bypass.
2. Install `ci_release.py`, `manifest.py`, `promote.py`, `household.py` and
   `check-production-editorial.py` together from the approved commit under
   `/opt/lifeinuk/editorial-ci/`, root-owned and root-writable only. Update
   the default version of the existing
   [LifeInUK-PublishEducationGuides SSM document](../infra/aws/ssm-editorial-publish.yml).
   The workflow name and reusable publish job path remain the same, preserving
   the existing OIDC trust. Keep the existing roles, S3 prefixes, credentials,
   backup script and release lock.
3. Verify the existing checker passes, the backend is healthy and loopback-only,
   both editorial route families are publicly inaccessible, and the legacy
   import role cannot invoke the publish document. Verify the exact installed
   script hashes and document parameters, then re-enable dispatch. The runner
   uses separate existing draft, review and approval credentials on the host.
   The GitHub runner sends only digests and the object version to SSM.
4. If rollout needs to be reverted, disable dispatch, restore the previous
   host scripts and SSM default document version, and verify the legacy paths.
   Restoring the runner does not withdraw any Guide already published.

### Legacy compatibility

Education and Household retain their original pinned manifests, separate
import and publish approvals, S3 object keys, and receipt schemas. Use their
original workflow choices only to finish or verify those releases. The two
legacy validators preserve their original boundaries, including Education's
school-only scope. New releases in those categories use the manifest option.
For the original operations and provisioning details, see the
[legacy release runbook at the previous revision](https://github.com/life-in-uk/backend/blob/617cd1a621d5da4afc2e79b7cce0c7ca3f5a6646/deploy/PUBLISHING.md).
