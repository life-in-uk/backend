"""Bind approval to one downloaded CI artifact, including its uncompressed Docker image ID."""
from pathlib import Path
import sys
import json
import os
import subprocess
import tarfile
import hashlib

from publisher import QR, authenticate, digest, require

sha, run, folder = sys.argv[1:]
path = Path(folder) / f"lifeinuk-backend-{sha[:12]}.tar.gz"
with path.open("rb") as stream:
    archive = hashlib.file_digest(stream, "sha256").hexdigest()
with tarfile.open(path) as tar:
    (entry,) = json.load(tar.extractfile("manifest.json"))
    require(entry["RepoTags"] == [f"lifeinuk-backend:{sha[:12]}"], "unexpected image tag")
    config = tar.extractfile(entry["Config"]).read()
    # The containerd store exposes the OCI manifest, not the config blob, as image ID.
    descriptor, = json.load(tar.extractfile("index.json"))["manifests"]
    manifest = tar.extractfile("blobs/sha256/" + descriptor["digest"].removeprefix("sha256:")).read()
    image = hashlib.sha256(manifest).hexdigest()
    require(descriptor["digest"] == "sha256:" + image and
            json.loads(manifest)["config"]["digest"] == "sha256:" + hashlib.sha256(config).hexdigest(),
            "inconsistent OCI image")
    require(json.loads(config)["config"]["Labels"]["org.opencontainers.image.revision"] == sha,
            "wrong revision label")
if run == "check-local-image":
    local = subprocess.check_output(["docker", "image", "inspect", "-f", "{{.Id}}", entry["RepoTags"][0]],
                                    text=True).strip()
    # The hosted runner can use the classic Docker store, which identifies the same
    # image by its config. Keep the production containerd identity in the proof.
    require(local in (descriptor["digest"], "sha256:" + hashlib.sha256(config).hexdigest()),
            "local image is neither archived config nor manifest")
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print("manifest=" + image, file=out)
    print(f"Verified image {local} in archive {archive}")
    sys.exit(0)
items = json.loads(subprocess.check_output(
    ["gh", "api", f"repos/life-in-uk/backend/actions/runs/{run}/artifacts"]))["artifacts"]
artifact, = [a for a in items if a["name"] == "backend-image" and not a["expired"]]
target = dict(commit=sha, run=run, artifact=str(artifact["id"]), zip=artifact["digest"].removeprefix("sha256:"),
              image=image, archive=archive, digest=digest(Path("deploy/publish")))
authenticate(target)
with open(os.environ["GITHUB_OUTPUT"], "a") as out, open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
    print("### Verified backend and publisher", file=summary)
    for key, value in target.items():
        print(f"{key}={value}", file=out)
        print(f"- {key} `{value}`", file=summary)
    print(f"bootstrap={int(target == QR)}", file=out)
