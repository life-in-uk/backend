#!/usr/bin/env python3
"""Render the complete editorial authorization policies locally. Makes no AWS calls."""

import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "deploy/publish"))
from release_environment import Target

SIGNER = "LifeInUK-EditorialUnifiedSigner"
INSTANCE_ROLE = "LifeInUK-EditorialUnifiedInstance"
DOCUMENT = "LifeInUK-PublishUnifiedGuides"
BRANCH = "refs/heads/main"


def policy(*statements):
    return {"Version": "2012-10-17", "Statement": list(statements)}


def grant(action, resource, *, conditions=None, principal=None):
    result = {"Effect": "Allow", "Action": action, "Resource": resource}
    if conditions:
        result["Condition"] = conditions
    if principal:
        result["Principal"] = principal
    return result


def render(target, repo, owner_id, repo_id, instance, key_id, key_admin):
    account = target.account
    repo_match = re.fullmatch(r"([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+)", repo)
    if not (repo_match and (repo.lower() == "life-in-uk/backend") == (target.name == "production")
            and re.fullmatch(r"[1-9][0-9]*", owner_id) and re.fullmatch(r"[1-9][0-9]*", repo_id)
            and re.fullmatch(r"i-[0-9a-f]{17}", instance)
            and re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", key_id)
            and re.fullmatch(rf"arn:aws:iam::{account}:role/[A-Za-z0-9+=,.@_-]+", key_admin)):
        raise ValueError("Invalid environment policy binding")
    owner, repository = repo_match.groups()
    role = f"arn:aws:iam::{account}:role/{SIGNER}"
    if key_admin in {role, f"arn:aws:iam::{account}:role/{INSTANCE_ROLE}"}:
        raise ValueError("KMS administration must be separate from the runner and signer")
    alias = "token.actions.githubusercontent.com"
    region = "eu-west-2"
    doc = f"arn:aws:ssm:{region}:{account}:document/{DOCUMENT}"
    host = f"arn:aws:ec2:{region}:{account}:instance/{instance}"
    key = f"arn:aws:kms:{region}:{account}:key/{key_id}"
    store = f"arn:aws:s3:::{target.bucket}"
    packages = f"{store}/editorial/unified/packages/*"
    audits = [f"{store}/editorial/unified/{kind}/*" for kind in ("receipts", "publications")]
    backups = f"{store}/postgres/life_in_uk-*-pre-unified-editorial.dump*"
    once = {"StringEquals": {"s3:if-none-match": "*", "aws:ResourceAccount": account}}
    same_account = {"StringEquals": {"aws:ResourceAccount": account}}
    algorithm = {"StringEquals": {"kms:SigningAlgorithm": "RSASSA_PKCS1_V1_5_SHA_256", "kms:MessageType": "RAW"}}
    claims = {"aud": "sts.amazonaws.com",
              "sub": f"repo:{owner}@{owner_id}/{repository}@{repo_id}:environment:production",
              "repository_id": repo_id, "repository_owner_id": owner_id,
              "ref": BRANCH, "environment": "production", "workflow": "Publish reviewed guides",
              "job_workflow_ref": f"{repo}/.github/workflows/editorial-unified-job.yml@{BRANCH}"}
    signer_trust = {"Effect": "Allow", "Action": "sts:AssumeRoleWithWebIdentity",
                    "Principal": {"Federated": f"arn:aws:iam::{account}:oidc-provider/{alias}"},
                    "Condition": {"StringEquals": {f"{alias}:{k}": v for k, v in claims.items()}}}
    runner_trust = {"Effect": "Allow", "Action": "sts:AssumeRole", "Principal": {"Service": "ec2.amazonaws.com"}}
    protected = [packages, *audits]
    return {
        "bucket-policy": policy(
            {"Sid": "EditorialRequireConditionalWrite", "Effect": "Deny", "Principal": "*",
             "Action": "s3:PutObject", "Resource": protected,
             "Condition": {"StringNotEquals": {"s3:if-none-match": "*"}}},
            {"Sid": "EditorialPreserveStoredVersions", "Effect": "Deny", "Principal": "*",
             "Action": ["s3:DeleteObject", "s3:DeleteObjectVersion"], "Resource": protected}),
        "signer-trust": policy(signer_trust),
        "signer-permissions": policy(
            grant("ssm:SendCommand", [doc, host]),
            grant("ssm:GetCommandInvocation", "*", conditions={"StringEquals": {"aws:RequestedRegion": region}}),
            grant("s3:PutObject", packages, conditions=once),
            grant("s3:GetObject", packages, conditions=same_account),
            grant("kms:Sign", key, conditions=algorithm)),
        "instance-trust": policy(runner_trust),
        "instance-permissions": policy(
            grant("ssm:UpdateInstanceInformation", "*",
                  conditions={"StringEquals": {"aws:RequestedRegion": region}}),
            grant([f"ssmmessages:{action}Channel" for action in ("CreateControl", "OpenControl", "CreateData", "OpenData")],
                  "*", conditions={"StringEquals": {"aws:RequestedRegion": region}}),
            grant("s3:GetObjectVersion", packages, conditions=same_account),
            grant("s3:GetObject", audits, conditions=same_account),
            grant("s3:PutObject", [*audits, backups], conditions=once)),
        "key-policy": policy(
            grant(["kms:DescribeKey", "kms:GetPublicKey", "kms:GetKeyPolicy", "kms:PutKeyPolicy",
                   "kms:ListResourceTags", "kms:TagResource", "kms:UntagResource", "kms:DisableKey", "kms:EnableKey",
                   "kms:ScheduleKeyDeletion", "kms:CancelKeyDeletion"], "*", principal={"AWS": key_admin}),
            grant("kms:Sign", "*", conditions=algorithm, principal={"AWS": role})),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("target", "repo", "owner-id", "repo-id", "instance", "key-id", "key-admin"):
        parser.add_argument("--" + field, required=True)
    args = parser.parse_args()
    target = Target.parse(Path(args.target).read_bytes())
    print(json.dumps(render(target, args.repo, args.owner_id, args.repo_id, args.instance,
                            args.key_id, args.key_admin), indent=2))


if __name__ == "__main__":
    main()
