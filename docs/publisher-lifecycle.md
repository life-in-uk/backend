# Publisher lifecycle and learning review

## Routine use

For content, review, merge green CI, then approve **Publish reviewed guides** on main. Check the receipt and existing automated acceptance. No host work or variable toggles. An unchanged seven-file digest works across content commits.

For a backend or publisher release, select the green main commit in **Deploy production**. Review the prepared image, migration and publisher identities. Approve production once. A healthy matching image skips transfer and restart, including QR-009 adoption. A later publisher change with a new backend commit and image identity still takes the ordinary backend release path. The host still checks the publisher. Re-run the same failed job after an interruption. Check the SSM command log, publisher stages, backup path, final result and public smoke. For an intentional image rollback select **rollback** and review schema compatibility as before. Content rollback remains a separate editorial decision.

## What changed and why

The deployment files digest covers Compose, scripts and related configuration. It never covered the separate editorial directory. The healthy-image shortcut could therefore leave an older Python module active. Adding it to the deployment digest alone would refuse the very update needed to resolve the mismatch.

The fixed controller lives outside both trees. It computes SHA-256 over sorted SHA-256 records for exactly seven files including household.py and check-production-editorial.py. It rejects links, extra entries, wrong owner or mode and unknown hashes. The runtime is a directory because legacy and unified publishers share imports. One Linux directory exchange keeps their existing paths and avoids partial combinations. This avoids introducing a package registry, daemon, container with host secrets or per-file repair workflow.

CI exercises a unique disposable Compose project on the hosted runner, using the tested image and historical pinned source fixture. No AWS identity, production mounts, database or credentials. It checks explicit STALE_CURRENT and ALREADY_USED refusals, API and byte-for-byte sitemap restoration, and integrity. It runs on every CI commit. Existing batch tests cover the five-locale path. On successful main builds a second artifact retains G3 output and binds backend-image ID, tar SHA-256, Docker image ID and publisher digest in its name. Evidence is scoped to that exact successful run and source tree. No cross-commit rehearsal cache.

The protected workflow reads the OCI manifest and config from the tested tar. The host independently checks the public GitHub push run, commit, CI path, successful conclusion, artifact ID, ZIP digest and proof name over HTTPS. Only the seven fixed raw paths at that SHA can be downloaded. Their combined digest must match the CI proof before activation. GitHub and protected main remain trust anchors. This separates code authorization from S3 upload authority. The pre-existing QR image has a single exact reviewed identity exception because its run predates the proof. Its preparation runs G3 on the original tar before approval. Missing proof for any other deploy, expiry, network failure or an incompatible Docker image format stops deployment.

The shared release flock spans the controller and image switch. Its nested release.sh uses a private lock while the parent holds the original. Publication, import and legacy recovery acquire the same original lock and verify the controller, committed pair and live files before loading publisher Python. Protected publication still checks content hashes and predecessor pins. The publishing role cannot install code. No IAM, trust, OIDC, S3, secret, environment approval or general command permission changes.

## Failure and recovery

A durable pending record precedes backup or staging. A verified root-only snapshot keyed by digest is retained for each version. Current and previous image identities select the corresponding snapshot. The controller stages and checks files, exchanges directories, then calls the existing image release only when required. It verifies the resulting pair and atomically records it before clearing pending. The application never loads publisher code.

- Lock busy, drift, wrong image or missing proof stops the operation. Investigate unexpected drift before retrying.
- A failed installation restores the prior publisher under the lock. Existing image health failure recovery and schema guards still apply. No database reversal. If the old image cannot be confirmed, pending continues to block publication. Do not delete journal files or force a switch.
- After interruption retry the same operation with identical inputs. The controller accepts only the recorded source or destination and verifies the backup. A completed request ID cannot toggle rollback twice. A new rollback dispatch after a completed rollback is a new decision. If image health or release history is ambiguous, hold publication for independent investigation.
- Local tests simulate interruption after pending, backup, candidate, stage, exchange, verification, image switch, state write, commit and restoration. They cover corrupt files, incorrect proof, duplicate rollback, lock contention and no-op execution. The Docker stack adapter supplies synthetic image identities and CI authority to the existing fake AWS test. Real production acceptance remains outstanding.

## Recovery after cutover

These actions assume first QR-009 adoption has committed. Until then follow the [cutover window](#cutover-window-and-partial-failure).

Use **Deploy production** on main with protected approval. Inspect the last workflow and SSM results before choosing an action. Keep publication on hold until public smoke and the protected publisher check pass. The controller uses the same release lock for every change. Never edit the journal, helper files or release history.

| Situation | Owner action | Stop conditions |
|---|---|---|
| Known release unhealthy, restarting or app container missing | Choose **rollback** for the recorded predecessor or **deploy** for a fresh green corrective SHA. Review migrations and schema compatibility as usual. | Unknown configured image, mismatched present container, unreadable Docker state or publisher drift. A failed switch and unhealthy fallback can still be followed by rollback once the prior identity is confirmed. |
| Interrupted switch with available evidence | Retry the original workflow with the same inputs. A new image already up must have a matching start or success record. Expect health, loopback Guide list, sitemap and robots checks and a durable success record naming the prior tag before the controller commits. | No matching receipt, failing smoke, changed inputs or stale proof. A failed retry leaves publication blocked. |
| Interrupted rollback or corrective deployment, including expired proof | Approve **recover** with blank ref and defaults. It checks the authenticated intent, retained identities, live files, snapshots, unchanged Flyway version and switch receipt. For a rollback, a switch from an outage or a recorded success it checks the target in place, repeats health and all three probes and pairs its publisher. | Stop on drift, missing evidence or schema change. Recovery cannot fetch or start a new candidate. A fresh deployment always needs approved evidence. |
| Target fails health or smoke during reconciliation | Look for `publisher outage` in release history. This records the actual location and keeps publication disabled. Retry **recover** if the app heals. Otherwise approve a fresh green corrective deployment or **rollback** if the recorded predecessor is distinct, available and schema compatible. | A failed recovery is never acceptance. If the rollback target itself is down, choose a new corrective build. Never force a journal reset. |
| Ordinary deployment interrupted before success with a healthy original app | **Recover** cancels an unswitched transaction or restores the original pair for an unconfirmed deployment. A failed return to the original image requires another **recover** to check the observed location before a fresh corrective action. | Stop on unknown identities, invalid snapshots or changed schema. No automatic database reversal. |
| Separately authorized emergency rollback already performed | Use **recover** with defaults. Only the journal's previous image can be adopted. The controller compares configured tag, full revision, Docker ID, actual running container, history, both retained publisher snapshots and the live digest. It repeats smoke, restores the matching publisher and swaps the recorded pair. | Missing history, unknown tag, incorrect image ID, changed helper, unhealthy target or failed smoke. Do not point the application at an arbitrary commit. |
| Already consistent | Repeating **recover** checks the committed pair and leaves it in place. | Repeating **rollback** in a new run instead selects the other image. |

Save the approved run ID, SSM command ID, RESULT line, release history entry and before/after identities. **Recover** accepts no candidate or path. Review the previous transaction before approval because recovery evaluates a recorded switch before manual reconciliation. If interrupted while restoring, retry **recover**. If cancellation leaves the original app unavailable, public smoke will fail. Use protected rollback or a new authenticated corrective deployment after the journal confirms cancellation. Do not resume publication just because the journal is clear.

### Recovery learning review

The previous deployment tells us what was running. It may be the very release that caused the incident. The controller records pre-switch health and checks the switch receipt before deciding whether cancellation is safe. An authenticated rollback or outage correction that is already serving can finish in place after smoke. When both sides fail, the journal retains a location for repair without granting permission to publish. This avoids treating either history or Docker health alone as proof of a good release.

The original guard answered two questions together. It authenticated an image and demanded that the application be serving traffic. Recovery needs the identity even during an outage. The controller now checks the configured image and any present container separately. It accepts absence only after an independent Docker listing. Publication and successful switch completion still require health.

A direct rollback moves the application without updating its publisher. The old guard correctly detected a mismatch but provided no bounded path back. A protected reconciliation of two recorded identities retains that protection. A generic reset would lose the evidence needed to distinguish a legitimate recovery from drift.

Docker health alone did not prove release.sh had completed smoke or written its rollback record. The retry now checks both. Fresh deployment still authenticates the entire CI tuple. Recovery uses protected local records and checksum-checked snapshots, so expiring the GitHub artifact cannot remove the path back to a known deployment. This avoids both permanent artifact retention and an authentication exception for new installations.

## One-time administrative change — separate review and owner approval required

This PR grants no authorization to apply the transition. Before merge schedule the cutover. New workflows require new document pins and will refuse writes until correctly configured. Read the cutover window and partial failure rules below before step 1. Keep the existing approval environments. An independent reviewer must bind the approved merge SHA, account, region, instance, exact document names, existing versions and SHA-256 of infra/aws/publisher-transition.sha256 in a change record. Record separate owner approval of those exact inputs and rollback plan. Stop if any identity differs.

1. From a clean checkout of the approved merge, compare the manifest digest to the independently approved record **before** executing the generator. Verify tracked inputs, produce the fixed admin payload locally and verify all seven entries. Keep controller.json private and outside source control.

   ```bash
   set -euo pipefail
   umask 077
   test "$(git rev-parse HEAD)" = "$APPROVED_MERGE"
   printf '%s  infra/aws/publisher-transition.sha256\n' "$APPROVED_MANIFEST_SHA" | sha256sum --check --strict
   grep -v '  controller.json$' infra/aws/publisher-transition.sha256 | sha256sum --check --strict
   python3 -IB deploy/ops/prepare-publisher-transition.py > controller.json
   sha256sum --check --strict infra/aws/publisher-transition.sha256
   ```

2. Confirm the pre-merge dispatch fence, drained jobs and absence of outstanding sessions as described below. Archive previous versions, hashes and pins. Confirm Linux directory exchange on the same filesystem, public GitHub API/raw HTTPS access, Docker identity format, original QR and rollback images and initial seven-file inventory. Expected prior digest is aca052581953e1935eca7887c95d20f1c14fadcd163bce10c0e7a58435394faa. Verify host prerequisites independently. Stop on mismatch.
3. Only the existing administrator may submit the approved controller.json parameters once through the private SSM administrative path (AWS-RunShellScript) to i-0d0c006308c9ffba0 in account 919693204623, eu-west-2. Save command ID and verified checksum output. It installs only /opt/lifeinuk/publisher.py, refuses overwrite and leaves publisher files untouched. Never grant this document to GitHub.
4. Through the same administrative change process publish the exact reviewed YAML to each existing fixed Command document below. Compare downloaded content to the approved sources, record SSM's returned version and SHA-256, set those pins in the protected environment and retire every callable unguarded version before restoring access. Document hash pins use SSM's hash. File checksums verify repository inputs separately. Keep the legacy emergency path disabled unless its existing document also has the reviewed guard.

   | Existing document | File under infra/aws | Version and SHA256 variable prefix |
   |---|---|---|
   | LifeInUK-BackendRelease | ssm-backend-release.yml | BACKEND_SSM_DOCUMENT |
   | LifeInUK-PublishUnifiedGuides | ssm-editorial-unified.yml | EDITORIAL_SSM_DOCUMENT |
   | LifeInUK-ImportEducationDrafts | ssm-editorial-import.yml | IMPORT_SSM_DOCUMENT |
   | LifeInUK-PublishEducationGuides (restricted recovery only) | ssm-editorial-publish.yml | Administrator only |

   Append _VERSION and _SHA256. Confirm GitHub cannot call general commands, old documents or edit documents. Confirm status works and verify refuses an unpaired runtime. If cutover fails keep dispatch fenced. Restore archived versions and pins only under the reviewed recovery decision with old writers disabled. No routine shell fallback.

### Cutover window and partial failure

**The prior manifest approval is invalid.** Independently review the reissued manifest, controller payload, all four document sources and this procedure together. Obtain separate owner approval before applying any part. Merge only during a scheduled window. Before merge drain runs, fence dispatch and record the pre-merge workflow commit, protected settings (including absent pins), document names, versions, default pointers, SSM hashes and exact downloaded YAML with independent hashes. Keep those archives outside this checkout. Record who can invoke each document. Do not expand the GitHub roles.

From merge until compatible pins and documents are installed, **status, deployment, automated rollback, recover, publication and import can all be unavailable**. The old documents lack the new parameters. The new workflows require version/hash pairs and the new controller. Do not run an old queued job against the new documents. Postpone merge if the owner cannot tolerate this interruption or the previous release cannot be recovered.

**Automated rollback and recover remain unavailable until initial QR-009 publisher adoption commits.** Reserve the owner and administrator through adoption. Check image health, artifact availability and rehearsal readiness before merge. Immediately after document and pin checks, run the [QR-009 synchronization](#qr-009-continuation-after-cutover) as the first protected deployment. Adoption requires the exact healthy QR image. Keep publication and import fenced.

If the app fails before adoption commits, halt cutover and drain all writers. A separately authorized administrator may use the existing emergency `scripts/release.sh rollback false` from the deployment directory under its normal lock only after checking the retained predecessor, release history, backup and schema compatibility. Record the identities, authorization, log and smoke results. Stop on any mismatch or failure. Do not adopt from the predecessor. Before retrying adoption, restore the exact healthy QR image under separately approved recovery controls. If pairing started, preserve the journal and require a reviewed paired recovery plan. Never edit state or enable legacy writers.

| Last completed step | Safe resume or rollback |
|---|---|
| No controller installed | Confirm no pending SSM execution. If the path is absent and no publisher state exists, retry only the exact approved payload. An inert temporary file is not a successful install. |
| Controller installed, documents incomplete | Do not rerun the no-overwrite payload. Independently check regular file, no symlink, root:root 0600, absolute path and approved SHA-256. Stop on mismatch or unexplained journal files. Continue with only the missing document changes. |
| Some documents or pins changed | Keep writers fenced. Inventory all versions and defaults, compare each downloaded document to approved YAML and record its SSM SHA-256. Reuse exact versions, finish missing ones and set both pins together for each caller. A file hash cannot substitute for the SSM hash. Retire every callable old version before releasing the fence because IAM does not restrict document version. |
| Cutover abandoned before first pairing | Under the separately approved rollback decision restore the matching pre-change workflows on protected main through reviewed revert. For each archived version still present verify content and restore the default. For a deleted version re-publish the archived YAML as a new version of the same document, or recreate the original name if absent. Compare content, record new version and SSM hash and repin callers that require pins. Restore deliberately absent variables only for callers that did not use them. Never assume old version numbers can be reused. Keep the inert controller inaccessible to old callers. |
| Adoption or a later transaction already began | Stop transition rollback. Preserve state and history. After first commit use the paired workflow recovery rules above. Before first commit require a separately reviewed paired restoration plan. Do not enable an old writer against a mixed installation. |

Stop on any unknown caller, changed permissions, unresolved job, missing trusted archive, wrong controller, mismatched document, conflicting pins or failed smoke. Keep dispatch fenced until the owner checks the matched workflow/document generation, protected approvals, version restrictions and status. Before first adoption expect the guarded publisher to refuse missing state. Enable only protected deployment for adoption. Restore publication separately after acceptance. A cutover rollback must not make an unguarded legacy publisher callable by routine GitHub jobs.

## QR-009 continuation after cutover

G0, G1 and all content reviews stand. Use **Deploy production**, deploy, a27f4c20b03dd113a33d09486ad1e3916b3ddae0, migrations none. Require CI 48227230573, artifact 16249355530 before expiry, and the original-image G3 PASS. Verify digest 2e592dd4f36642bbf20bbb4a8a782f91a4ff9686405d158b1dba0d7dd686570d. First adoption checks the known old publisher and preserves 2ac249241488 as rollback. Expect unchanged image, Flyway 19, 81 Guides, 405 locales, 465 public URLs, QR-009 absent and Travel services healthy. Confirm the saved ZIP SHA-256 07c329fe74648558d860f68c6158f7e18c73254123c27a57bd88eec019e889ea and offline release_manifest.load with the matching helpers. Preserve original evidence. Keep editorial dispatch paused until G2 and G3 acceptance and owner release authorization. Then restore the original setting once and separately approve the matching publication preview. Never use the earlier manual helper installation.
