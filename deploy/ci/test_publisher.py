import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import subprocess
from functools import cache
import unittest
from unittest.mock import patch

import publisher as p

RUNTIME = Path(__file__).resolve().parents[1] / "publish"


@cache
def source(commit, name):
    return subprocess.check_output(["git", "show", f"{commit}:deploy/publish/{name}"], cwd=RUNTIME)


class Interrupted(BaseException):
    """Simulate loss of the process, bypassing normal error handlers."""


class Lifecycle(unittest.TestCase):
    def setUp(self):
        mask = os.umask(0o077)
        self.addCleanup(os.umask, mask)
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.image = p.identity(p.QR)
        self.enterContext(patch.object(p, "running", side_effect=lambda **kw: self.image))
        self.enterContext(patch.object(p.Controller, "configured", side_effect=lambda *pairs: self.image))
        self.enterContext(patch.object(p.Controller, "status", return_value={
            "flyway_version": "19", "rollback_image": p.tag(p.LEGACY)}))
        self.enterContext(patch.object(p, "download", side_effect=self.copy))
        self.reset()

    def reset(self):
        self.c = p.Controller(Path(self.enterContext(tempfile.TemporaryDirectory())))
        self.c.live.mkdir()
        self.copy(p.LEGACY, self.c.live)
        self.assertEqual(p.digest(self.c.live, True), p.LEGACY["digest"])

    def copy(self, pair, directory):
        for name in p.FILES:
            (directory / name).write_bytes(source(pair["commit"], name))

    def deploy(self, request="1"):
        self.c.change("deploy", p.QR, [], request)

    def test_bootstrap_no_restart_or_rewrite_and_all_seven_files_guarded(self):
        with patch.object(self.c, "release") as release:
            self.deploy()
            inode = self.c.live.stat().st_ino
            self.deploy("2")
            self.assertEqual(inode, self.c.live.stat().st_ino)
            release.assert_not_called()
        self.c.guard(p.QR["digest"])
        with self.assertRaises(RuntimeError):
            self.c.guard(p.LEGACY["digest"])
        for name in p.FILES:
            path = self.c.live / name
            raw = path.read_bytes()
            path.write_bytes(raw + b"# drift")
            with self.assertRaises(RuntimeError):
                self.c.guard(p.QR["digest"])
            with self.assertRaises(RuntimeError):
                self.deploy("3")
            path.write_bytes(raw)

    def test_extra_files_links_modes_and_unrecorded_state_fail_closed(self):
        with self.assertRaises(RuntimeError):
            self.c.guard(p.LEGACY["digest"])
        extra = self.c.live / "extra.py"
        extra.touch()
        with self.assertRaises(RuntimeError):
            self.deploy()
        extra.unlink()
        path = self.c.live / "manifest.py"
        path.chmod(0o644)
        with self.assertRaises(RuntimeError):
            self.deploy()
        path.unlink()
        path.symlink_to(RUNTIME / path.name)
        with self.assertRaises(RuntimeError):
            self.deploy()

    def test_crash_after_each_stage_blocks_execution_until_retry(self):
        for point in ("pending", "backup", "candidate", "staged", "exchanged", "verified",
                      "image", "recorded", "committed"):
            with self.subTest(point=point):
                self.reset()

                def interrupt(stage):
                    if stage == point:
                        os._exit(42)

                child = os.fork()
                if child == 0:
                    # No cleanup or exception handlers, matching an unexpected process exit.
                    try:
                        with patch.object(p, "checkpoint", side_effect=interrupt):
                            self.deploy()
                    except BaseException:
                        os._exit(1)
                    os._exit(0)
                self.assertEqual(os.waitstatus_to_exitcode(os.waitpid(child, 0)[1]), 42)
                self.c = p.Controller(self.c.root)
                if point != "committed":
                    with self.assertRaises(RuntimeError):
                        self.c.guard(p.QR["digest"])
                    with self.assertRaises(RuntimeError):
                        self.c.change("rollback", None, [], "5")
                self.deploy()
                self.c.guard(p.QR["digest"])
                self.assertEqual(p.digest(self.c.store / p.LEGACY["digest"], True), p.LEGACY["digest"])

    def test_bad_installed_bytes_automatically_restored(self):
        def damage(stage):
            if stage == "exchanged":
                (self.c.live / "manifest.py").write_bytes(b"corrupt")

        with patch.object(p, "checkpoint", side_effect=damage), self.assertRaisesRegex(RuntimeError, "installed"):
            self.deploy()
        self.assertEqual(p.digest(self.c.live), p.LEGACY["digest"])
        self.deploy()
        self.c.guard(p.QR["digest"])

    def test_failed_postcheck_restores_and_retry_succeeds(self):
        def fail(stage):
            if stage == "verified":
                raise RuntimeError("postcheck")

        with patch.object(p, "checkpoint", side_effect=fail), self.assertRaisesRegex(RuntimeError, "postcheck"):
            self.deploy()
        self.assertEqual(p.digest(self.c.live), p.LEGACY["digest"])
        self.deploy()
        self.c.guard(p.QR["digest"])

    def test_interrupted_restore(self):
        def fail(stage):
            if stage == "verified":
                raise RuntimeError("postcheck")
            if stage == "restored":
                raise Interrupted

        with patch.object(p, "checkpoint", side_effect=fail), self.assertRaises(Interrupted):
            self.deploy()
        with self.assertRaises(RuntimeError):
            self.c.guard(p.QR["digest"])
        self.deploy()
        self.c.guard(p.QR["digest"])

    def test_corrupt_download_or_backup_never_activated(self):
        with patch.object(p, "download", side_effect=lambda pair, dest: self.copy(p.LEGACY, dest)):
            with self.assertRaisesRegex(RuntimeError, "snapshot hash"):
                self.deploy()
        self.assertEqual(p.digest(self.c.live), p.LEGACY["digest"])
        (self.c.store / p.LEGACY["digest"] / "manifest.py").write_bytes(b"")
        with self.assertRaisesRegex(RuntimeError, "corrupt"):
            self.deploy()

    def test_rollback_crash_after_switch_and_duplicate_do_not_toggle(self):
        self.deploy()

        def switch(*args):
            self.image = p.identity(p.LEGACY)
            raise Interrupted

        self.c.root.joinpath("releases.log").write_text(
            f"t rollback start image={p.tag(p.LEGACY)} previous={p.tag(p.QR)} flyway=19\n")
        with patch.object(p, "inspect_image", return_value=p.identity(p.LEGACY)), \
             patch.object(self.c, "smoke"), \
             patch.object(self.c, "release", side_effect=switch) as release:
            with self.assertRaises(Interrupted):
                self.c.change("rollback", None, ["false"], "2")
            with self.assertRaises(RuntimeError):
                self.c.guard(p.LEGACY["digest"])
            for _ in range(2):
                self.c.change("rollback", None, ["false"], "2")
            release.assert_called_once()
        self.c.guard(p.LEGACY["digest"])
        self.assertEqual(json.loads(self.c.state.read_text())["previous"], p.QR)

    def test_failed_image_switch_restores_previously_committed_publisher(self):
        self.deploy()
        with patch.object(p, "inspect_image", return_value=p.identity(p.LEGACY)), \
             patch.object(self.c, "release", side_effect=RuntimeError("health failed")):
            with self.assertRaisesRegex(RuntimeError, "health failed"):
                self.c.change("rollback", None, ["false"], "2")
        self.c.guard(p.QR["digest"])
        self.assertFalse(self.c.pending.exists())

    def test_new_image_and_unchanged_runtime_need_no_directory_swap(self):
        self.deploy()
        target = dict(p.QR, commit="a"*40, image="b"*64)

        def switch(*args):
            self.image = p.identity(target)

        with patch.object(p, "authenticate"), patch.object(self.c, "release", side_effect=switch), \
             patch.object(p, "exchange") as exchange:
            self.c.change("deploy", target, [], "2")
            exchange.assert_not_called()
        self.c.guard(target["digest"])
        self.assertEqual(json.loads(self.c.state.read_text())["previous"], p.QR)

    def test_source_cannot_be_authorized_by_upload_checksum(self):
        target = dict(p.QR, run="123")
        run = dict(id=123, event="push", path=".github/workflows/ci.yml", head_branch="main",
                   conclusion="success", head_sha=target["commit"])
        image = dict(name="backend-image", id=int(target["artifact"]), digest="sha256:" + target["zip"],
                     expired=False)
        proof = dict(name="verified-{artifact}-{archive}-{image}-{digest}".format(**target), expired=False)

        def verify(t, r=run, items=(image, proof)):
            with patch.object(p, "fetch", side_effect=[json.dumps(r), json.dumps(dict(artifacts=items))]):
                p.authenticate(t)

        verify(target)
        for key in target:
            with self.assertRaises(RuntimeError):
                verify(dict(target, **{key: "1" * len(target[key])}))
        for change in [dict(event="pull_request"), dict(head_branch="dev"), dict(conclusion="failure"),
                       dict(path="another.yml")]:
            with self.assertRaises(RuntimeError):
                verify(target, run | change)
        with self.assertRaises(RuntimeError):
            verify(target, items=[image])


class CommandBoundary(unittest.TestCase):
    def test_every_editorial_entry_point_locks_then_authenticates_before_execution(self):
        import fcntl
        import yaml
        import hashlib
        repo = RUNTIME.parents[1]
        controller_sha = hashlib.sha256(Path(p.__file__).read_bytes()).hexdigest()
        docs = sorted((repo / "infra/aws").glob("ssm-editorial-*.yml"))
        self.assertEqual(len(docs), 3)
        for doc in docs:
            with self.subTest(doc=doc), tempfile.TemporaryDirectory() as work:
                raw = doc.read_text()
                self.assertIn(controller_sha, raw)
                script, = yaml.safe_load(raw)["mainSteps"][0]["inputs"]["runCommand"]
                self.assertLess(script.index("flock -n 8"), script.index("publisher.py guard"))
                self.assertLess(script.index("publisher.py guard"), script.index("editorial-ci/"))
                # Execute the real shell envelope with a deliberately failing guard.
                root = Path(work)
                stub = root / "publisher.py"
                stub.write_text("print('guard reached')\nraise SystemExit(42)\n")
                script = script.replace("/opt/lifeinuk", work).replace("/run/lock", work)
                script = script.replace(controller_sha, hashlib.sha256(stub.read_bytes()).hexdigest())
                with (root / "lifeinuk-release.lock").open("w") as lock:
                    fcntl.flock(lock, fcntl.LOCK_EX)
                    def execute():
                        return subprocess.run(["sh", "-c", script], capture_output=True,
                                              text=True, timeout=3, env={"SSM_publisher": "a"*64})
                    busy = execute()
                    self.assertNotEqual(busy.returncode, 0)
                    self.assertNotIn("guard reached", busy.stdout)
                self.assertEqual(execute().returncode, 42)
                stub.write_text("raise SystemExit(99)")
                self.assertEqual(execute().returncode, 1)
