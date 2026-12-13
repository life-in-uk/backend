# Publisher lifecycle and learning review

## Routine use

For content, review, merge green CI, then approve **Publish reviewed guides** on main. Check the receipt and existing automated acceptance. No host work or variable toggles. An unchanged seven-file digest works across content commits.

For a backend or publisher release, select the green main commit in **Deploy production**. Review the prepared image, migration and publisher identities. Approve production once. A healthy matching image skips transfer and restart. The host still checks the publisher. Re-run the same failed job after an interruption. Check the SSM command log, publisher stages, backup path, final result and public smoke. For an intentional image rollback select **rollback** and review schema compatibility as before. Content rollback remains a separate editorial decision.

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

## One-time administrative change — separate review and owner approval required

This PR grants no authorization to apply the transition. Before merge schedule the cutover. New workflows require new document pins and will refuse writes until correctly configured. Keep the existing approval environments. An independent reviewer must bind the approved merge SHA, account, region, instance, exact document names, existing versions and SHA-256 of infra/aws/publisher-transition.sha256 in a change record. Record separate owner approval of those exact inputs and rollback plan. Stop if any identity differs.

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

2. Pause dispatch once, drain running and waiting jobs and fence old document callers, including outstanding sessions. Archive previous versions, hashes and pins. Confirm Linux directory exchange on the same filesystem, public GitHub API/raw HTTPS access, Docker identity format, original QR and rollback images and initial seven-file inventory. Expected prior digest is aca052581953e1935eca7887c95d20f1c14fadcd163bce10c0e7a58435394faa. Verify host prerequisites independently. Stop on mismatch.
3. Only the existing administrator may submit the approved controller.json parameters once through the private SSM administrative path (AWS-RunShellScript) to i-0d0c006308c9ffba0 in account 919693204623, eu-west-2. Save command ID and verified checksum output. It installs only /opt/lifeinuk/publisher.py, refuses overwrite and leaves publisher files untouched. Never grant this document to GitHub.
4. Through the same administrative change process publish the exact reviewed YAML to each existing fixed Command document below. Compare downloaded content to the approved sources, record SSM's returned version and SHA-256, set those pins in the protected environment and retire every callable unguarded version before restoring access. Document hash pins use SSM's hash. File checksums verify repository inputs separately. Keep the legacy emergency path disabled unless its existing document also has the reviewed guard.

   | Existing document | File under infra/aws | Version and SHA256 variable prefix |
   |---|---|---|
   | LifeInUK-BackendRelease | ssm-backend-release.yml | BACKEND_SSM_DOCUMENT |
   | LifeInUK-PublishUnifiedGuides | ssm-editorial-unified.yml | EDITORIAL_SSM_DOCUMENT |
   | LifeInUK-ImportEducationDrafts | ssm-editorial-import.yml | IMPORT_SSM_DOCUMENT |
   | Existing restricted recovery document only | ssm-editorial-publish.yml | Administrator only |

   Append _VERSION and _SHA256. Confirm GitHub cannot call general commands, old documents or edit documents. Confirm status works and verify refuses an unpaired runtime. If cutover fails keep dispatch fenced. Restore archived versions and pins only under the reviewed recovery decision with old writers disabled. No routine shell fallback.

## QR-009 continuation after cutover

G0, G1 and all content reviews stand. Use **Deploy production**, deploy, a27f4c20b03dd113a33d09486ad1e3916b3ddae0, migrations none. Require CI 48227230573, artifact 16249355530 before expiry, and the original-image G3 PASS. Verify digest 2e592dd4f36642bbf20bbb4a8a782f91a4ff9686405d158b1dba0d7dd686570d. First adoption checks the known old publisher and preserves 2ac249241488 as rollback. Expect unchanged image, Flyway 19, 81 Guides, 405 locales, 465 public URLs, QR-009 absent and Travel services healthy. Confirm the saved ZIP SHA-256 07c329fe74648558d860f68c6158f7e18c73254123c27a57bd88eec019e889ea and offline release_manifest.load with the matching helpers. Preserve original evidence. Keep editorial dispatch paused until G2 and G3 acceptance and owner release authorization. Then restore the original setting once and separately approve the matching publication preview. Never use the earlier manual helper installation.
