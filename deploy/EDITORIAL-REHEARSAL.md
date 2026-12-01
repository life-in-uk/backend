# Editorial authorization rehearsal

Run only with a separately confirmed sandbox AWS account and separate approval
to provision. The links and CLI commands below define the plan. Use
`eu-west-2`, an isolated GitHub repository, synthetic content, and new
short-lived credentials. The exact F5 archive is exercised separately on
isolated local PostgreSQL. Keep the approved F5 files and all production
credentials, backups, databases, access roles and hosted zone out of AWS
rehearsal resources.

## Resources and limit

| Resource | Sandbox configuration |
| --- | --- |
| GitHub | Temporary private repo with required reviewers enabled, protected `main`, immutable OIDC subject and protected environment named `production` within that repo. Only main, named owner reviewer, administrator bypass off. |
| IAM | Same-account GitHub OIDC provider. Reuse it if already present. Dedicated `LifeInUK-EditorialUnifiedSigner` and `LifeInUK-EditorialUnifiedInstance` roles and one instance profile. Separate existing same-account admin for setup and teardown. |
| S3 | One private, versioned, bucket-owner-enforced bucket named `lifeinuk-editorial-sandbox-<account>-eu-west-2`, SSE-S3, all public access blocks. Apply the rendered write-once bucket policy. |
| KMS | One customer-managed `RSA_2048` `SIGN_VERIFY` key, no alias, using rendered key policy. Its signing role gets only the fixed algorithm and RAW message. |
| SSM | New `LifeInUK-PublishUnifiedGuides` command document, version 1, rendered permissions for exactly one EC2 instance. Contemporary SSM Agent with `ENV_VAR` interpolation. |
| Compute | One standard-credit Linux `t3.medium`, one encrypted 20 GiB gp3 volume deleted on termination, IMDSv2 required, one temporary public IPv4. Reuse an isolated public subnet or create one internet-gateway route. No NAT, load balancer, SSH ingress, or production peering. |
| TLS edge | Reuse a test DNS zone and an HTTPS certificate for an isolated hostname. Forward **only** public GET Guide API requests to the loopback backend. Allow TCP 443 while the rehearsal runs so GitHub-hosted preflight can read synthetic fixtures. Close ingress when finished. Expose neither editorial paths nor the database. |

Budget six hours. Allow about **$0.35–$0.50 before tax** and stop at the
accepted **$1 planning allowance**. At $0.0472/hour the instance is $0.28,
20 GiB gp3 is about $0.02 for six hours, and IPv4 is $0.03. KMS prorating
and limited KMS/S3 requests and transfer fit the rest. Use AWS CloudTrail
event history and standard EC2 Run Command. Reusing test DNS avoids a new
hosted-zone charge. Stop and re-estimate if the sandbox requires paid
network appliances, new DNS hosting or more runtime. Check regional rates
at execution. [EC2 On-Demand](https://aws.amazon.com/ec2/pricing/on-demand/)
[Amazon EBS](https://aws.amazon.com/ebs/pricing/)
[VPC](https://aws.amazon.com/vpc/pricing/)
[AWS KMS](https://aws.amazon.com/kms/pricing/)

## Provisioning sequence

1. Confirm the sandbox account ID, admin profile, instance-image/AMI ID,
   subnet, test DNS name and the GitHub reviewer. Record disposable
   resources with tag `Purpose=editorial-auth-rehearsal` and an expiration
   time. Confirm the profile gives the sandbox ID before every provisioning
   or cleanup session. Use a CLI wrapper or pass the profile on every call.

   ```bash
   sandbox_aws() { aws --profile "$EDITORIAL_SANDBOX_PROFILE" --region eu-west-2 "$@"; }
   test "$(sandbox_aws sts get-caller-identity --query Account --output text)" = "$EDITORIAL_SANDBOX_ID"
   test "$EDITORIAL_SANDBOX_ID" != 919693204623
   ```

2. Put the exact PR head on protected `main` in the isolated repository.
   Record repository ID and owner ID from `gh api repos/<sandbox-repo>`.
   Retain or enable the immutable OIDC subject. Require owner review, a
   main-only branch rule and no administrator bypass in the sandbox
   environment. Confirm a successful main push CI run on that head. Set
   the repository and environment target variables described in
   [Publishing](PUBLISHING.md) with `name: "sandbox"`. Leave dispatch
   disabled during setup. Confirm existing GitHub tier supports required
   reviewers on a private test repo before provisioning AWS.
3. Create the bucket with `s3api create-bucket` and
   `LocationConstraint=eu-west-2`. Apply `put-public-access-block` with all
   four values true, `put-bucket-ownership-controls` with
   `BucketOwnerEnforced`, `put-bucket-versioning` with `Status=Enabled`,
   and `put-bucket-encryption` with AES256. Reuse the sandbox account's
   GitHub OIDC provider if its URL is
   `https://token.actions.githubusercontent.com` and audience includes
   `sts.amazonaws.com`. Otherwise create the sandbox-only provider.
4. Render policies initially with the all-zero UUID and a placeholder
   `i-00000000000000000`; use this pass only for trust, instance, key, and
   bucket policies. The Admin role ARN must belong to the sandbox.
   Create the two roles with `iam create-role` and the rendered trust
   documents. Add the instance role to its profile and attach the exact
   instance permissions. Attach the rendered bucket policy. Let the
   roles propagate, then create the key using `kms create-key --key-spec
   RSA_2048 --key-usage SIGN_VERIFY --policy file://key-policy.json`.
   Record the actual key ID. The invoking admin must be the named policy
   admin and have `kms:CreateKey` in the sandbox. Leave the KMS lockout
   safety check enabled. Export the public key with `kms get-public-key
   --query PublicKey --output text`.

   ```bash
   python3 -B infra/aws/render-editorial-unified.py --target sandbox-target.json \
     --repo "$EDITORIAL_SANDBOX_REPO" --owner-id "$EDITORIAL_SANDBOX_OWNER_ID" \
     --repo-id "$EDITORIAL_SANDBOX_REPO_ID" --instance "$EDITORIAL_SANDBOX_INSTANCE" \
     --key-id "$EDITORIAL_SANDBOX_KEY_ID" --key-admin "$EDITORIAL_SANDBOX_KEY_ADMIN" > policies.json
   jq -r 'keys[]' policies.json | while read -r name; do
     jq --arg name "$name" '.[$name]' policies.json > "$name.json"
   done
   ```

5. Launch one instance using the profile, the specified volume, `HttpTokens=required`
   and the sandbox security group. Use a sandbox-only administrator bootstrap
   to transfer the checksum-verified tested JAR, host scripts and synthetic
   fixture data from the exact head. If using S3 for transfer, use a dedicated
   `bootstrap/<commit>/` prefix and a temporary same-account read grant,
   remove the grant after verification, and delete those versions at cleanup.
   Do not use production AMIs or snapshots. Install PostgreSQL 16 and Java
   21, then use the repo's isolated stack conventions and the synthetic
   fixture for a mixed new/replacement release. Generate new independent draft,
   review and runner credentials on the instance. Use a separate synthetic
   owner identity only to seed the predecessor, and remove its credential
   before the routine test. Verify public edge route allowlist and backend
   loopback binding. Confirm initial public and local catalogue counts.
6. Re-render policies with the actual instance and key IDs. Attach only the
   signer policy. Create the new SSM document with
   `ssm create-document --name LifeInUK-PublishUnifiedGuides --document-type Command
   --document-format YAML --content file://infra/aws/ssm-editorial-unified.yml`.
   Inspect `list-document-versions` and `describe-document --document-version 1`;
   use the numeric version and reported SHA-256 in protected GitHub vars.
   Compare deployed file checksums, KMS key, role, account, bucket versioning
   and node identity with the recorded settings. Enable the sandbox dispatch.

## Evidence to collect

- Keep the protected job pending without approving. The prepare job must
  finish without AWS credentials and there must be no signer use, S3 upload,
  Run Command, draft or publication. Test separate wrong-repository,
  wrong-branch, unprotected, and wrong-workflow identities and require STS
  refusal or caller-path refusal before credentials are requested.
- With the proper protected identity, confirm only the approved target can
  assume the role. Attempt the legacy document, generic shell document,
  another instance, alternate KMS key, and nonconditional package upload.
  Require denial. Check the new document has only the fixed version and
  refuses legacy inputs and malformed or oversized authorization fields.
- Approve a synthetic mixed release once. Record GitHub approval and run ID,
  STS/KMS/SSM identity evidence, archive checksum and exact S3 version, backup
  and checkpoint hashes, receipt, public API/catalogue counts, and audited
  predecessor history. Confirm orphan draft/review identities and a signed
  capability alone cannot publish through loopback. Test changed manifest,
  wrong version, sandbox-to-other-audience refusal, expiry after a lock wait,
  missing reviews, stale parents, and failed backup or immutable checkpoint
  with no publication.
- Interrupt after one committed Guide in a test run. Redo protected approval
  with the exact manifest and object version. Verify committed rows were
  reused, remaining targets completed once, and receipt recovery retains the
  correct hashes and history. Verify a fresh rollback revision on the synthetic
  data and confirm no wait for the frontend-owned public sitemap.

## Cleanup sequence

1. Disable GitHub dispatch, cancel waiting runs, disable signer trust and
   revoke active sessions. Disable the KMS key. Save only redacted evidence
   and hashes in the private review record. Keep capabilities, keys, dumps
   and credentials out of it.
2. Close test ingress and delete the DNS record. Terminate the instance,
   wait for termination, then confirm all tagged volumes and associated
   public addresses are gone. Delete any leftover disposable security group,
   route table, subnet, gateway, or VPC. Preserve any shared sandbox network.
3. Delete the SSM document. Remove the ephemeral bucket policy, abort
   incomplete multipart uploads, then list and delete **all** object versions
   and delete markers in paginated batches. Confirm the bucket is empty and
   delete it. Remove IAM inline policies, detach the instance role, and delete
   the disposable profile and roles. Remove the GitHub OIDC provider only if
   created solely for this rehearsal.
4. Schedule seven-day KMS deletion using `kms schedule-key-deletion
   --pending-window-in-days 7`. Record and verify the pending deletion date,
   then follow up to confirm deletion. Remove the sandbox GitHub environment
   and repository if disposable. Remove any temporary role grants and token
   access. Confirm EC2, EBS, IPv4, S3 and SSM inventories are empty for the
   rehearsal and check cost once billing data arrives.
