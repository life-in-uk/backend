"""Fixed host controller. Run under the shared release flock, outside the runtime it checks."""
import ctypes
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = Path("/opt/lifeinuk")
FILES = sorted(("ci_release.py", "manifest.py", "release_manifest.py", "unified_release.py",
                "household.py", "check-production-editorial.py", "promote.py"))
# Reviewed cutover pair. The previous image used the exact pre-Travel seven-file tree.
LEGACY = dict(commit="2ac249241488802872bbf4f93290c28bee66fe30",
              image="71c59f04c69cd73251c00bc36ac70d2c03349c12729c78a3ebbe15d1a0e0eec7",
              digest="aca052581953e1935eca7887c95d20f1c14fadcd163bce10c0e7a58435394faa")
QR = dict(commit="a27f4c20b03dd113a33d09486ad1e3916b3ddae0",
          image="472bf97cbbd38856487be840740ff7d5fd1e6bd9e7172757a853c28df5d0afc6",
          digest="2e592dd4f36642bbf20bbb4a8a782f91a4ff9686405d158b1dba0d7dd686570d",
          archive="c69f4535208bb750a39b907b8f1c2275398cb4ec5d4531270997707401346feb",
          run="48227230573", artifact="16249355530",
          zip="462fcb9d760cdddb37f44dc9adf02a9c1b3eb95098631d56fa41ed4e614bcb1f")


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(directory, secure=False):
    if secure:
        check_mode(directory, stat.S_IFDIR | 0o700)
        require(sorted(p.name for p in directory.iterdir()) == FILES, "unexpected publisher inventory")
    result = hashlib.sha256()
    for name in FILES:
        path = directory / name
        if secure:
            check_mode(path, stat.S_IFREG | 0o600)
        require(not path.is_symlink(), "publisher symlink")
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        result.update(f"{sha}  {name}\n".encode())
    return result.hexdigest()


def check_mode(path, mode):
    s = path.lstat()
    require((s.st_uid, s.st_gid, s.st_mode) == (os.geteuid(), os.getegid(), mode),
            f"unsafe ownership or mode: {path}")


def fetch(host, path):
    conn = http.client.HTTPSConnection(host, timeout=15)
    try:
        conn.request("GET", path, headers={"User-Agent": "lifeinuk-release"})
        response = conn.getresponse()
        data = response.read(512001)
        require(response.status == 200 and len(data) <= 512000, "GitHub source unavailable")
        return data
    finally:
        conn.close()


def authenticate(target):
    # The S3 uploader cannot mint a successful main push or its CI artifact inventory.
    if target == QR:
        return
    for key, value in target.items():
        pattern = {"commit": "[a-f0-9]{40}", "run": "[1-9][0-9]{0,18}", "artifact": "[1-9][0-9]{0,18}"}
        require(re.fullmatch(pattern.get(key, "[a-f0-9]{64}"), value), "invalid release identity")
    url = "/repos/life-in-uk/backend/actions/runs/" + target["run"]
    run = json.loads(fetch("api.github.com", url))
    require(run["event"] == "push" and run["head_branch"] == "main" and
            run["path"] == ".github/workflows/ci.yml" and run["conclusion"] == "success" and
            run["head_sha"] == target["commit"] and str(run["id"]) == target["run"], "untrusted CI run")
    artifacts = json.loads(fetch("api.github.com", url + "/artifacts"))["artifacts"]
    images = [a for a in artifacts if a["name"] == "backend-image" and not a["expired"]]
    require(len(images) == 1 and str(images[0]["id"]) == target["artifact"] and
            images[0]["digest"] == "sha256:" + target["zip"], "image artifact mismatch")
    proof = "verified-{artifact}-{archive}-{image}-{digest}".format(**target)
    require(any(a["name"] == proof and not a["expired"] for a in artifacts), "missing CI proof")


def download(target, directory):
    for name in FILES:
        data = fetch("raw.githubusercontent.com",
                     f"/life-in-uk/backend/{target['commit']}/deploy/publish/{name}")
        (directory / name).write_bytes(data)


def inspect_image(name, container=False):
    fields = '{{index .Config.Labels "org.opencontainers.image.revision"}} '
    fields += '{{.Image}} {{.State.Health.Status}}' if container else '{{.Id}} healthy'
    revision, image, health = subprocess.check_output(
        ["docker", "inspect", "--type", "container" if container else "image", "-f", fields, name],
        text=True).split()
    require(health == "healthy" and image.startswith("sha256:"), "unhealthy image")
    return revision, image[7:]


def running():
    return inspect_image("lifeinuk-app-1", True)


def identity(pair):
    return pair["commit"], pair["image"]


def tag(pair):
    return "lifeinuk-backend:" + pair["commit"][:12]


def sync_dir(path):
    fd = os.open(path, os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def save(path, value):
    tmp = path.with_suffix(".tmp")
    with tmp.open("w") as out:
        json.dump(value, out, sort_keys=True)
        out.flush()
        os.fsync(out)
    tmp.replace(path)
    sync_dir(path.parent)


def exchange(left, right):
    # Linux renameat2(RENAME_EXCHANGE), same filesystem. Never unlink the live path.
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.renameat2(-100, bytes(left), -100, bytes(right), 2):
        raise OSError(ctypes.get_errno(), "publisher exchange failed")
    sync_dir(left.parent)
    sync_dir(right.parent)


def checkpoint(stage):
    print("publisher_stage=" + stage, flush=True)


class Controller:
    def __init__(self, root):
        self.root = root
        self.live = root / "editorial-ci"
        self.store = root / "publisher-state"
        self.state = self.store / "current.json"
        self.pending = self.store / "pending.json"

    def guard(self, expected):
        require(not self.pending.exists() and self.state.exists(), "publisher transition incomplete")
        current = json.loads(self.state.read_text())["current"]
        require(current["digest"] == expected == digest(self.live, True), "publisher drift: run Deploy production")
        require(running() == identity(current), "backend/publisher mismatch")
        print("publisher_verified=" + expected, flush=True)

    def snapshot(self, pair, source=None):
        dest = self.store / pair["digest"]
        if not dest.exists():
            tmp = Path(tempfile.mkdtemp(dir=self.store))
            try:
                if source:
                    shutil.copytree(source, tmp, dirs_exist_ok=True)
                else:
                    download(pair, tmp)
                require(digest(tmp, True) == pair["digest"], "snapshot hash mismatch")
                for name in FILES:
                    with (tmp / name).open("rb") as file:
                        compile(file.read(), name, "exec")
                        os.fsync(file.fileno())
                sync_dir(tmp)
                tmp.rename(dest)
                sync_dir(self.store)
            finally:
                if tmp.exists():
                    shutil.rmtree(tmp)
        require(digest(dest, True) == pair["digest"], "corrupt publisher snapshot")
        return dest

    def install(self, want, allowed):
        actual = digest(self.live, True)
        if actual == want:
            return
        require(actual == allowed, "unexpected live publisher")
        stage = self.store / "stage"
        if stage.exists():
            shutil.rmtree(stage)
        shutil.copytree(self.store / want, stage)
        require(digest(stage, True) == want, "staging failed")
        for name in FILES:
            with (stage / name).open("rb") as file:
                os.fsync(file.fileno())
        sync_dir(stage)
        checkpoint("staged")
        exchange(self.live, stage)
        try:
            checkpoint("exchanged")
            require(digest(self.live, True) == want, "installed checksum mismatch")
        except Exception:
            # We still own the lock and know exactly which directory we just exchanged.
            require(digest(stage, True) == allowed, "previous directory changed")
            exchange(self.live, stage)
            require(digest(self.live, True) == allowed, "restore failed")
            raise

    def release(self, *args):
        # Parent flock serializes all writers. Give the nested release script its own lock.
        subprocess.run([self.root / "scripts/release.sh", *args], check=True, pass_fds=(8,),
                       env=dict(os.environ, RELEASE_LOCK=str(self.store / "inner.lock")))

    def change(self, action, target, args, request):
        self.store.mkdir(mode=0o700, exist_ok=True)
        check_mode(self.store, stat.S_IFDIR | 0o700)
        if self.pending.exists():
            tx = json.loads(self.pending.read_text())
            require(tx["action"] == action and (action == "rollback" or tx["target"] == target),
                    "retry interrupted transaction first")
            before, target = tx["before"], tx["target"]
            require(tx["args"] == args, "retry with the original release inputs")
        else:
            if self.state.exists():
                before = json.loads(self.state.read_text())
                self.guard(before["current"]["digest"])
                if before["request"] == request:
                    require(action == before["action"] and (action == "rollback" or target == before["current"]),
                            "request reused")
                    print("RESULT publisher request already committed")
                    return
            else:
                require(target == QR and running() == identity(QR), "expected QR-009 bootstrap")
                before = {"current": dict(QR, digest=LEGACY["digest"]), "previous": LEGACY}
            if action == "rollback":
                target = before["previous"]
                require(target, "no previous pair")
            tx = dict(action=action, target=target, before=before, request=request, args=args)
        old = before["current"]
        print("publisher_transition", json.dumps(tx, sort_keys=True), flush=True)
        if action == "deploy":
            authenticate(target)
        else:
            require(inspect_image(tag(target)) == identity(target), "rollback image mismatch")
        current = running()
        require(current in (identity(old), identity(target)), "unexpected image")
        if not self.pending.exists():
            require(digest(self.live, True) == old["digest"], "unexpected prior publisher")
            if old == target:
                print("RESULT publisher and image unchanged")
                return
            require(identity(old) != identity(target) or old["digest"] != target["digest"],
                    "different artifact for already installed image")
            save(self.pending, tx)
            checkpoint("pending")
        try:
            backup = self.snapshot(old, self.live)
            print("publisher_backup=" + str(backup), flush=True)
            checkpoint("backup")
            if action == "rollback":
                require((self.store / target["digest"]).exists(), "missing rollback snapshot")
            self.snapshot(target)
            checkpoint("candidate")
            self.install(target["digest"], old["digest"])
            checkpoint("verified")
            if current != identity(target):
                if action == "rollback":
                    status = subprocess.check_output([self.root / "scripts/release.sh", "status"],
                        env=dict(os.environ, RELEASE_LOCK=str(self.store / "inner.lock")), text=True)
                    require("rollback_image=" + tag(target) in status.splitlines(), "rollback history mismatch")
                self.release(action, *args)
            checkpoint("image")
            require(running() == identity(target) and digest(self.live, True) == target["digest"],
                    "final verification failed")
            previous = before["previous"] if identity(old) == identity(target) else old
            save(self.state, dict(current=target, previous=previous, action=action, request=request))
            checkpoint("recorded")
        except Exception:
            self.install(old["digest"], target["digest"])
            checkpoint("restored")
            if running() == identity(old):
                if "request" in before:
                    save(self.state, before)
                else:
                    self.state.unlink(missing_ok=True)
                self.pending.unlink()
                sync_dir(self.store)
            raise
        self.pending.unlink()
        sync_dir(self.store)
        checkpoint("committed")
        print("RESULT publisher=" + target["digest"])


def main():
    action, *args = sys.argv[1:]
    if action == "digest":
        print(digest(Path(args[0])))
        return
    require(os.geteuid() == 0, "root required")
    os.umask(0o077)
    controller = Controller(ROOT)
    if action == "guard":
        controller.guard(*args)
        return
    require(action in ("deploy", "rollback"), "invalid action")
    request = args.pop(0)
    require(re.fullmatch("[1-9][0-9]{0,18}", request), "invalid run id")
    target = None
    if action == "deploy":
        run, artifact, zip_sha, image, runtime, *args = args
        target = dict(commit=args[0], archive=args[1], run=run, artifact=artifact,
                      zip=zip_sha, image=image, digest=runtime)
    controller.change(action, target, args, request)


if __name__ == "__main__":
    main()
