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
import time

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


APP = "lifeinuk-app-1"


def journal(path):
    check_mode(path, stat.S_IFREG | 0o600)
    return json.loads(path.read_text())


def inspect_image(name, container=False, healthy=True):
    fields = '{{index .Config.Labels "org.opencontainers.image.revision"}} '
    if container:
        fields += '{{.Image}} {{if .State.Health}}{{.State.Health.Status}}{{else}}missing{{end}}'
    else:
        fields += '{{.Id}} healthy'
    revision, image, health = subprocess.check_output(
        ["docker", "inspect", "--type", "container" if container else "image", "-f", fields, name],
        text=True).split()
    require((not healthy or health == "healthy") and image.startswith("sha256:"), "unhealthy image")
    return revision, image[7:]


def running(healthy=True):
    return inspect_image(APP, True, healthy)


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
        check_mode(self.store, stat.S_IFDIR | 0o700)
        state = journal(self.state)
        require(state["action"] != "outage", "outage requires recovery")
        current = state["current"]
        require(current["digest"] == expected == digest(self.live, True), "publisher drift: run Deploy production")
        require(self.configured(current) == running() == identity(current), "backend/publisher mismatch")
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

    def configured(self, *known):
        """Authenticate the configured image even when the application is down."""
        names = [line[10:] for line in (self.root / ".env").read_text().splitlines()
                 if line.startswith("APP_IMAGE=")]
        matches = [pair for pair in known if pair and names == [tag(pair)]]
        require(matches and inspect_image(names[0]) == identity(matches[0]), "unknown configured image")
        return identity(matches[0])

    def container(self):
        try:
            return running(healthy=False)
        except subprocess.CalledProcessError:
            # Inspection failure alone is not evidence of absence (e.g. daemon outage).
            ids = subprocess.check_output(["docker", "ps", "-aq", "--filter", f"name=^/{APP}$"], text=True)
            require(not ids.strip(), "cannot inspect existing app")
            return None

    def observed(self, *known):
        configured = self.configured(*known)
        require(self.container() in (None, configured), "container/configuration mismatch")
        return configured

    def smoke(self):
        # Same loopback acceptance as release.sh smoke(). Never infer it from Docker health.
        for path in ("/api/guides", "/sitemap.xml", "/robots.txt"):
            body = subprocess.check_output(["curl", "-fsS", "--max-time", "10",
                                            "http://127.0.0.1:8080" + path])
            if path == "/api/guides":
                require(isinstance(json.loads(body), list), "invalid Guide response")

    def history(self):
        return [line.split()[1:] for line in (self.root / "releases.log").read_text().splitlines()
                if re.match(r"^\S+ (deploy|rollback) (start|ok|failed) ", line)]

    def switch_receipt(self, action, target, old, manual=False):
        history = self.history()
        require(history, "missing release history")
        event = history[-1]
        fields = [f"image={tag(target)}", f"previous={tag(old)}"]
        if manual:
            last = next((row for row in reversed(history) if row[1] == "ok"), None)
            require(last and last[2:4] in (fields, [f"image={tag(old)}", f"previous={tag(target)}"]),
                    "unknown manual rollback history")
        else:
            require(event[:2] in ([action, "start"], [action, "ok"]) and event[2:4] == fields,
                    "missing switch receipt")
        return event[1]

    def complete_switch(self, action, target, old, request, manual=False):
        """Finish a known switch after a crash, or reconcile the previous image only."""
        require(running() == identity(target), "recovery target unhealthy")
        self.switch_receipt(action, target, old, manual)
        fields = [f"image={tag(target)}", f"previous={tag(old)}"]
        self.smoke()
        require(running() == identity(target) and self.configured(target) == identity(target),
                "image changed during smoke")
        self.record(f"{action} ok {' '.join(fields)} image_id=sha256:{target['image']} "
                    f"recovered_by={request} smoke=passed")

    def record(self, message):
        with (self.root / "releases.log").open("a") as out:
            print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), message, file=out)
            out.flush()
            os.fsync(out.fileno())

    def status(self):
        result = subprocess.check_output([self.root / "scripts/release.sh", "status"],
            env=dict(os.environ, RELEASE_LOCK=str(self.store / "inner.lock")), text=True)
        return dict(line.split("=", 1) for line in result.splitlines() if "=" in line)

    def recover(self, request):
        """Reconcile only recorded identities under the release lock."""
        check_mode(self.store, stat.S_IFDIR | 0o700)
        committed = journal(self.state) if self.state.exists() else None
        if self.pending.exists() or (committed and committed["action"] == "outage"):
            tx = journal(self.pending) if self.pending.exists() else committed["transaction"]
            before, target = tx["before"], tx["target"]
            old = before["current"]
            live = digest(self.live, True)
            require(live in (old["digest"], target["digest"]), "publisher drift")
            require(inspect_image(tag(old)) == identity(old), "retained image mismatch")
            configured = self.configured(old, target)
            actual = self.container()
            if committed:
                require(committed == before or committed.get("transaction") == tx or (
                        committed["current"] == target and
                        committed["action"] == tx["action"] and committed.get("started_by") == tx["request"]),
                        "pending release does not match committed state")
            else:
                require(target == QR and before == {"current": dict(QR, digest=LEGACY["digest"]),
                                                    "previous": LEGACY}, "missing committed state")
            backup = self.store / old["digest"]
            if backup.exists() or configured != identity(old) or live != old["digest"]:
                require(digest(backup, True) == old["digest"], "corrupt prior snapshot")
            require(actual in (None, identity(old), identity(target)), "unknown recovery container")
            if configured != identity(old) or actual not in (None, identity(old)) or tx.get("restoring"):
                status = self.status()
                require(tx["flyway"].isdigit() and status["flyway_version"] == tx["flyway"],
                        "schema changed: stop for reviewed database recovery")
                if actual == identity(old) and configured != actual:
                    # Interrupted after writing APP_IMAGE but before replacing the container.
                    self.configure(old)
                elif configured == identity(target) or actual == identity(target):
                    require(configured == identity(target) or tx.get("restoring"),
                            "unexpected recovery configuration")
                    receipt = self.switch_receipt(tx["action"], target, old)
                    if tx["action"] == "rollback" or not tx.get("prior_healthy") or receipt == "ok":
                        self.finish_recovery(tx, request, receipt)
                        return
                    # Cancel an unconfirmed ordinary deploy only with a healthy pre-switch sample.
                    save(self.pending, dict(tx, restoring=True))
                    self.restore_image(old)
                    previous = before["previous"]
                    self.record(f"rollback ok image={tag(old)} previous={tag(previous)} "
                                f"recovered_by={request} smoke=passed")
            self.observed(old)
            self.install(old["digest"], target["digest"])
            self.record(f"publisher aborted request={tx['request']} recovered_by={request} image={tag(old)}")
            self.discard(before)
            print("RESULT pending release cancelled, prior pair retained", tag(old), old["digest"])
            return

        before = journal(self.state)
        old, previous = before["current"], before["previous"]
        actual = self.observed(old, previous)
        if actual == identity(old):
            self.guard(old["digest"])
            print("RESULT already reconciled")
            return
        require(previous and actual == identity(previous), "not the previous release")
        require(inspect_image(tag(old)) == identity(old), "missing rollback counterpart")
        require(digest(self.live, True) in (old["digest"], previous["digest"]), "publisher drift")
        for pair in (old, previous):
            require(digest(self.store / pair["digest"], True) == pair["digest"], "invalid retained evidence")
        self.complete_switch("rollback", previous, old, request, manual=True)
        self.install(previous["digest"], old["digest"])
        save(self.state, dict(current=previous, previous=old, request=request, action="recover"))
        self.guard(previous["digest"])
        print("RESULT reconciled previous release", tag(previous), previous["digest"])

    def finish_recovery(self, tx, request, receipt):
        # This root-only intent was saved after authentication. It can reconcile
        # the recorded switch, never download or start a candidate.
        before, target, action = tx["before"], tx["target"], tx["action"]
        old = before["current"]
        require((action == "rollback" and target == before["previous"]) or
                (action == "deploy" and tx["args"][:2] == [target["commit"], target["archive"]]),
                "inconsistent switch intent")
        require(digest(self.store / target["digest"], True) == target["digest"],
                "corrupt target snapshot")
        if self.configured(old, target) != identity(target):
            require(tx.get("restoring") and self.container() == inspect_image(tag(target)) == identity(target),
                    "unknown restoration target")
            self.configure(target)
        self.install(target["digest"], old["digest"])
        try:
            self.complete_switch(action, target, old, request)
        except (RuntimeError, subprocess.CalledProcessError, ValueError):
            # A failed location is useful for the next protected change, but
            # cannot authorize publication. Retain the intent for another probe.
            self.observed(target)
            previous = old if receipt == "ok" else before["previous"]
            self.record(f"publisher outage request={request} image={tag(target)}")
            self.discard(dict(current=target, previous=previous, action="outage",
                              request=request, transaction=tx))
            raise
        self.discard(dict(current=target, previous=old, action=action,
                          request=request, started_by=tx["request"]))
        self.guard(target["digest"])
        print("RESULT reconciled interrupted switch", tag(target), target["digest"])

    def configure(self, old):
        env = self.root / ".env"
        with tempfile.NamedTemporaryFile(dir=self.root, mode="w", delete=False) as out:
            tmp = Path(out.name)
            for line in env.read_text().splitlines():
                print("APP_IMAGE=" + tag(old) if line.startswith("APP_IMAGE=") else line, file=out)
            out.flush()
            os.fsync(out.fileno())
        tmp.chmod(stat.S_IMODE(env.stat().st_mode))
        tmp.replace(env)
        sync_dir(self.root)

    def restore_image(self, old):
        self.configure(old)
        subprocess.run(["docker", "compose", "up", "-d", "--no-deps", "--wait",
                        "--wait-timeout", "300", "--pull", "never", "app"], cwd=self.root,
                       check=True, pass_fds=(8,))
        require(running() == identity(old), "restored image not healthy")
        self.smoke()

    def discard(self, before):
        if "request" in before:
            save(self.state, before)
        else:
            self.state.unlink(missing_ok=True)
        self.pending.unlink(missing_ok=True)
        sync_dir(self.store)

    def change(self, action, target, args, request):
        self.store.mkdir(mode=0o700, exist_ok=True)
        check_mode(self.store, stat.S_IFDIR | 0o700)
        if self.pending.exists():
            tx = journal(self.pending)
            require(not tx.get("restoring"), "finish recovery first")
            require(tx["action"] == action and (action == "rollback" or tx["target"] == target),
                    "retry identical inputs or approve recover to cancel pending work")
            before, target = tx["before"], tx["target"]
            require(tx["args"] == args, "retry with the original release inputs")
        else:
            if self.state.exists():
                before = journal(self.state)
                self.observed(before["current"])
                require(digest(self.live, True) == before["current"]["digest"], "publisher drift")
                if request in (before["request"], before.get("started_by")):
                    require(action == before["action"] and (action == "rollback" or target == before["current"]),
                            "request reused")
                    self.guard(before["current"]["digest"])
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
        current = self.observed(old, target)
        require(current in (identity(old), identity(target)), "unexpected image")
        if not self.pending.exists():
            require(digest(self.live, True) == old["digest"], "unexpected prior publisher")
            if old == target:
                self.guard(old["digest"])
                print("RESULT publisher and image unchanged")
                return
            require(identity(old) != identity(target) or old["digest"] != target["digest"],
                    "different artifact for already installed image")
            if identity(old) != identity(target):
                status = self.status()
                tx["flyway"] = status["flyway_version"]
                tx["prior_healthy"] = before.get("action") != "outage" and status.get("app_health") == "healthy"
                require(tx["flyway"].isdigit(), "unknown pre-switch schema")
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
                    require(self.status()["rollback_image"] == tag(target), "rollback history mismatch")
                self.release(action, *args)
            elif identity(old) != identity(target):
                self.complete_switch(action, target, old, request)
            checkpoint("image")
            require(self.configured(target) == running() == identity(target)
                    and digest(self.live, True) == target["digest"],
                    "final verification failed")
            previous = before["previous"] if identity(old) == identity(target) else old
            save(self.state, dict(current=target, previous=previous, action=action, request=request,
                                  started_by=tx["request"]))
            checkpoint("recorded")
        except Exception:
            self.install(old["digest"], target["digest"])
            checkpoint("restored")
            if self.observed(old, target) == identity(old):
                self.discard(before)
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
    require(action in ("deploy", "rollback", "recover"), "invalid action")
    request = args.pop(0)
    require(re.fullmatch("[1-9][0-9]{0,18}", request), "invalid run id")
    if action == "recover":
        require(not args, "recover takes no release inputs")
        controller.recover(request)
        return
    target = None
    if action == "deploy":
        run, artifact, zip_sha, image, runtime, *args = args
        target = dict(commit=args[0], archive=args[1], run=run, artifact=artifact,
                      zip=zip_sha, image=image, digest=runtime)
    controller.change(action, target, args, request)


if __name__ == "__main__":
    main()
