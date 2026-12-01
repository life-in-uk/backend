"""Submit the immutable archive from the protected GitHub publication job."""

from base64 import b64encode
import json
import os
from pathlib import Path
import subprocess
import sys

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


def submit(archive, env):
    ci.require(env["GITHUB_REF"] == "refs/heads/main" and env["GITHUB_EVENT_NAME"] == "workflow_dispatch"
               and env["ENABLED"] == "true", "Publication requires the protected main workflow.")
    archive_sha, manifest_sha = env["PREPARED_ARCHIVE_SHA"], env["PREPARED_MANIFEST_SHA"]
    ci.checked_bytes(archive, archive_sha)
    release_manifest.load(archive, manifest_sha)
    version = upload(archive, archive_sha)
    subprocess.run(["deploy/ci/ssm-release.sh", "publish", f"packageSha256={archive_sha}",
                    f"packageVersion={version}", f"manifestSha256={manifest_sha}",
                    f"runId={env['GITHUB_RUN_ID']}", f"attempt={env['GITHUB_RUN_ATTEMPT']}"], check=True)


if __name__ == "__main__":
    try:
        submit(Path(sys.argv[1]), os.environ)
    except (ci.Refused, subprocess.CalledProcessError, OSError, ValueError, KeyError):
        raise SystemExit("Editorial package upload or fixed SSM command failed. Check the workflow output.")
