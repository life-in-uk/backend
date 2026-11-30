"""Protected GitHub job. Upload a bounded artifact and sign the exact approved object identity."""

import argparse
from base64 import b64encode, urlsafe_b64encode, b64decode
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

import ci_release as ci
import release_manifest


def aws(*args):
    return subprocess.run(["aws", *args], check=True, capture_output=True, text=True).stdout


def upload(archive, archive_sha):
    key = f"editorial/unified/packages/{archive_sha}.zip"
    args = ("--bucket", ci.BUCKET, "--key", key)
    checksum = b64encode(bytes.fromhex(archive_sha)).decode()
    try:
        obj = json.loads(aws("s3api", "put-object", *args, "--body", str(archive), "--if-none-match", "*",
                             "--server-side-encryption", "AES256", "--checksum-algorithm", "SHA256",
                             "--checksum-sha256", checksum))
    except subprocess.CalledProcessError:
        obj = json.loads(aws("s3api", "head-object", *args, "--checksum-mode", "ENABLED"))
    ci.require(obj.get("ChecksumSHA256") == checksum and obj.get("VersionId") not in {None, "", "null"},
               "Immutable uploaded package version or checksum differs.")
    return obj["VersionId"]


def token(claim, key):
    raw = ci.encoded(claim)
    with tempfile.TemporaryDirectory() as temp:
        message = Path(temp) / "claim.json"
        message.write_bytes(raw)
        result = json.loads(aws("kms", "sign", "--key-id", key, "--message", f"fileb://{message}",
                                "--message-type", "RAW", "--signing-algorithm", "RSASSA_PKCS1_V1_5_SHA_256"))
    signed = b64decode(result["Signature"], validate=True)
    return ".".join(urlsafe_b64encode(value).decode().rstrip("=") for value in (raw, signed))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    env = os.environ
    try:
        ci.require(env["GITHUB_REF"] == "refs/heads/main" and env["GITHUB_EVENT_NAME"] == "workflow_dispatch"
                   and env["ENABLED"] == "true", "Unified publication requires the protected main workflow.")
        archive_sha, manifest_sha = env["PREPARED_ARCHIVE_SHA"], env["PREPARED_MANIFEST_SHA"]
        ci.checked_bytes(args.archive, archive_sha)
        release_manifest.load(args.archive, manifest_sha)
        version = upload(args.archive, archive_sha)
        issued = int(time.time())
        claim = {"audience": "lifeinuk-backend-editorial-production-v1", "commit": env["GITHUB_SHA"],
                 "runId": env["GITHUB_RUN_ID"], "attempt": env["GITHUB_RUN_ATTEMPT"], "packageSha256": archive_sha,
                 "packageVersion": version, "manifestSha256": manifest_sha, "issuedAt": issued, "expiresAt": issued + 1800}
        authorization = token(claim, env["EDITORIAL_SIGNING_KEY_ARN"])
        print(f"::add-mask::{authorization}", flush=True)
        subprocess.run(["deploy/ci/ssm-release.sh", "publish", "release=unified", f"packageSha256={archive_sha}",
                        f"packageVersion={version}", f"manifestSha256={manifest_sha}", f"authorization={authorization}"],
                       check=True)
    except (ci.Refused, subprocess.CalledProcessError, OSError, ValueError, KeyError):
        # A subprocess error may contain the capability in its arguments.
        parser.exit(1, "Protected editorial authorization or execution failed. See the fixed SSM command output.\n")


if __name__ == "__main__":
    main()
