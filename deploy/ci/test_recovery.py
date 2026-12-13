"""Review reproductions with the real controller, release.sh and disposable Docker/HTTP doubles."""
import contextlib
import fcntl
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import publisher as p
from test_publisher import source

DEPLOY = Path(__file__).resolve().parents[1]
NEW = dict(p.QR, commit="c"*40, image="d"*64, run="999", artifact="888", digest=p.LEGACY["digest"])


class Recovery(unittest.TestCase):
    def setUp(self):
        self.addCleanup(os.umask, os.umask(0o077))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.c = p.Controller(self.root)
        self.c.live.mkdir()
        self.copy(p.LEGACY, self.c.live)
        self.enterContext(patch.object(p, "download", side_effect=self.copy))
        self.auth = self.enterContext(patch.object(p, "authenticate", wraps=p.authenticate))
        self.enterContext(patch.object(p, "fetch", side_effect=self.github))
        self.script = self.root / "scripts/release.sh"
        shutil.copytree(DEPLOY / "scripts", self.script.parent)
        for name in ("nginx", "db", "systemd"):
            (self.root / name).mkdir()
        (self.root / "compose.yml").touch()
        (self.root / ".env").write_text("APP_IMAGE=" + p.tag(p.QR) + "\n")
        (self.root / "releases.log").write_text(f"t deploy ok image={p.tag(p.QR)} previous={p.tag(p.LEGACY)} x\n")
        self.script.with_name("backup.sh").write_text("#!/bin/sh\necho /scratch/test.dump\n")
        self.db = self.root / "docker.json"
        self.db.write_text(json.dumps(dict(running=p.tag(p.QR), health={}, flyway=19,
            images={p.tag(t): [t["commit"], "sha256:" + t["image"]] for t in (p.QR, p.LEGACY, NEW)})))
        # BASH_ENV supplies doubles even after the unchanged release.sh prepends system paths.
        (self.root / "docker").symlink_to(DEPLOY / "test/recovery-docker.py")
        (self.root / "curl").write_text("""#!/bin/sh
echo "$*" >> "$LIFEINUK_DIR/smoke"
test ! -e "$LIFEINUK_DIR/deny-smoke" || exit 22
case "$*" in *api/guides*) echo '[]';; esac
""")
        (self.root / "curl").chmod(0o700)
        (self.root / "shell").write_text("""
docker() {
    "$LIFEINUK_DIR/docker" "$@" || return $?
    if [[ " $* " == *" up "* && -e "$LIFEINUK_DIR/crash" ]]; then
        # Only in the isolated test child. Exit the switch before wait_app and record.
        [[ "$0" == "$LIFEINUK_DIR/scripts/release.sh" ]] && kill -KILL "$$"
        exit 77
    fi
}
curl() { "$LIFEINUK_DIR/curl" "$@"; }
sleep() { :; }
""")
        self.enterContext(patch.dict(os.environ, LIFEINUK_DIR=str(self.root), BASH_ENV=str(self.root / "shell"),
            PATH=f"{self.root}:/usr/bin:/bin", RELEASE_ENV="/dev/null", BACKUP_S3_URI="s3://bucketx/p/",
            RELEASE_LOCK=str(self.root / "hand.lock"), RELEASE_HEALTH_SECONDS="2"))
        self.digest = subprocess.check_output(["bash", "-c",
            'source "$LIFEINUK_DIR/scripts/common.sh"; deploy_files_digest "$LIFEINUK_DIR"'], text=True).strip()
        lock = self.enterContext((self.root / "outer.lock").open("w"))
        fcntl.flock(lock, fcntl.LOCK_EX)
        if lock.fileno() != 8:
            try:
                saved = os.dup(8)
            except OSError:
                self.addCleanup(os.close, 8)
            else:
                self.addCleanup(os.close, saved)
                self.addCleanup(os.dup2, saved, 8)
            os.dup2(lock.fileno(), 8)
        self.deploy(p.QR, "1")

    @staticmethod
    def copy(pair, directory):
        for name in p.FILES:
            (directory / name).write_bytes(source((p.LEGACY if pair == NEW else pair)["commit"], name))

    @staticmethod
    def github(host, path):
        if path.endswith("/artifacts"):
            return json.dumps(dict(artifacts=[
                dict(name="backend-image", expired=False, id=888, digest="sha256:" + NEW["zip"]),
                dict(name="verified-{artifact}-{archive}-{image}-{digest}".format(**NEW), expired=False)]))
        return json.dumps(dict(id=999, event="push", head_branch="main", path=".github/workflows/ci.yml",
                               conclusion="success", head_sha=NEW["commit"]))

    def update(self, **changes):
        self.db.write_text(json.dumps(json.loads(self.db.read_text()) | changes))

    def deploy(self, pair=NEW, request="2"):
        self.c.change("deploy", pair, [pair["commit"], pair["archive"], self.digest, "none"], request)

    def rollback(self):
        self.c.change("rollback", None, ["false"], "3")

    def assert_pair(self, pair):
        self.assertEqual(p.running(), p.identity(pair))
        self.c.guard(pair["digest"])
        self.assertFalse(self.c.pending.exists())

    def test_unhealthy_rollback(self):
        self.down("unhealthy")

    def test_restart_loop_rollback(self):
        self.down("starting")

    def test_missing_container_rollback(self):
        self.down("missing")

    def down(self, health):
        self.deploy()
        self.update(health={p.tag(NEW): health})
        with self.assertRaises((RuntimeError, subprocess.CalledProcessError)):
            self.c.guard(NEW["digest"])
        self.rollback()
        self.assert_pair(p.QR)

    def test_corrective_deploy_from_unhealthy(self):
        self.update(health={p.tag(p.QR): "unhealthy"})
        self.deploy()
        self.auth.assert_called_with(NEW)
        self.assert_pair(NEW)

    def test_failed_switch_and_unhealthy_fallback_allow_rollback(self):
        self.update(fail_switch={p.tag(t): "unhealthy" for t in (NEW, p.QR)})
        with self.assertRaises((subprocess.CalledProcessError, RuntimeError)):
            self.deploy()
        self.assertFalse(self.c.pending.exists())
        self.rollback()
        self.assert_pair(p.LEGACY)

    def test_manual_rollback_then_reconcile_and_resume(self):
        self.deploy()
        subprocess.run([self.script, "rollback", "false"], check=True)
        with self.assertRaises(RuntimeError):
            self.c.guard(NEW["digest"])
        self.c.recover("4")
        self.assert_pair(p.QR)
        state = self.c.state.read_bytes()
        self.c.recover("5")
        self.assertEqual(state, self.c.state.read_bytes())
        self.rollback()
        self.assert_pair(NEW)

    def test_manual_env_fallback(self):
        self.deploy()
        (self.root / ".env").write_text("APP_IMAGE=" + p.tag(p.QR) + "\n")
        self.update(running=p.tag(p.QR))
        self.c.recover("4")
        self.assert_pair(p.QR)
        self.rollback()
        self.assert_pair(NEW)

    def test_reject_unknown_backend_and_publisher(self):
        self.deploy()
        self.update(running=p.tag(p.LEGACY))
        with self.assertRaises(RuntimeError):
            self.c.recover("4")
        subprocess.run([self.script, "rollback", "false"], check=True)
        (self.c.live / "manifest.py").write_text("drift")
        with self.assertRaises(RuntimeError):
            self.c.recover("5")
        self.assertEqual(json.loads(self.c.state.read_text())["current"], NEW)

    def crash(self, rollback=False):
        flag = self.root / "crash"
        flag.touch()
        pid = os.fork()
        if pid == 0:
            original = self.c.release
            def switch(*args):
                try:
                    original(*args)
                except subprocess.CalledProcessError as error:
                    os._exit(77 if error.returncode == -9 else 1)
            self.c.release = switch
            try:
                self.rollback() if rollback else self.deploy()
            finally:
                os._exit(1)
        self.assertEqual(os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]), 77)
        flag.unlink()
        self.assertTrue(self.c.pending.exists())
        self.assertIn("rollback start" if rollback else "deploy start", (self.root / "releases.log").read_text().splitlines()[-1])

    def test_switch_retry_requires_smoke_and_preserves_rollback(self):
        self.crash()
        deny = self.root / "deny-smoke"
        deny.touch()
        with self.assertRaises(subprocess.CalledProcessError):
            self.deploy()
        self.assertTrue(self.c.pending.exists())
        deny.unlink()
        self.deploy()
        self.assert_pair(NEW)
        smoke = (self.root / "smoke").read_text()
        for path in ("/api/guides", "/sitemap.xml", "/robots.txt"):
            self.assertIn(path, smoke)
        self.rollback()
        self.assert_pair(p.QR)

    def test_expired_after_switch_restores_known_pair(self):
        self.crash()
        self.auth.side_effect = RuntimeError("expired")
        with self.assertRaisesRegex(RuntimeError, "expired"):
            self.deploy()
        self.c.recover("4")
        self.assert_pair(p.QR)
        self.rollback()
        self.assert_pair(p.LEGACY)

    def test_recovery_rejects_changed_schema_or_tampered_backup(self):
        self.crash()
        self.update(flyway=20)
        with self.assertRaisesRegex(RuntimeError, "schema changed"):
            self.c.recover("4")
        self.update(flyway=19)
        (self.c.store / p.QR["digest"] / "manifest.py").write_text("drift")
        with self.assertRaisesRegex(RuntimeError, "corrupt prior"):
            self.c.recover("5")
        self.assertTrue(self.c.pending.exists())
        self.assertEqual(p.running(), p.identity(NEW))

    def test_unknown_tag_or_conflicting_container_prevents_recovery(self):
        self.deploy()
        images = json.loads(self.db.read_text())["images"]
        images[p.tag(p.QR)][1] = "sha256:" + "f"*64
        self.update(images=images)
        (self.root / ".env").write_text("APP_IMAGE=" + p.tag(p.QR) + "\n")
        with self.assertRaisesRegex(RuntimeError, "unknown configured"):
            self.c.recover("4")
        self.assertEqual(json.loads(self.c.state.read_text())["current"], NEW)

    def test_expired_after_exchange_does_not_grant_new_deploy(self):
        def interrupt(stage):
            if stage == "exchanged":
                raise KeyboardInterrupt
        with patch.object(p, "checkpoint", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            self.deploy()
        self.auth.side_effect = RuntimeError("expired")
        with self.assertRaisesRegex(RuntimeError, "expired"):
            self.deploy()
        self.c.recover("4")
        self.assert_pair(p.QR)
        with self.assertRaisesRegex(RuntimeError, "expired"):
            self.deploy()
        self.assert_pair(p.QR)

    def outage_switch(self, bad=False):
        health = {p.tag(p.QR): "unhealthy"}
        if bad:
            health[p.tag(NEW)] = "unhealthy"
        self.update(health=health)
        self.crash()
        self.assertEqual(p.journal(self.c.pending)["target"], NEW)

    def test_interrupted_rollback_keeps_healthy_target_and_request_identity(self):
        self.deploy()
        self.update(health={p.tag(NEW): "unhealthy"})
        self.crash(rollback=True)
        (self.root / "smoke").unlink()
        with patch.object(self.c, "restore_image", side_effect=AssertionError):
            self.c.recover("4")
            self.assert_pair(p.QR)
            self.assertEqual(len((self.root / "smoke").read_text().splitlines()), 3)
            self.c.recover("5")
            self.rollback()  # retry the same dispatch
            self.assert_pair(p.QR)
        self.update(health={})
        self.deploy(request="6")
        self.assert_pair(NEW)

    def test_manual_rollback_during_failed_restoration(self):
        self.deploy()
        self.update(health={p.tag(NEW): "unhealthy"})
        self.crash(rollback=True)
        p.save(self.c.pending, dict(p.journal(self.c.pending), restoring=True))
        with self.assertRaises(RuntimeError):
            self.c.restore_image(NEW)  # reproduce the prior controller's failed restoration
        subprocess.run([self.script, "rollback", "false"], check=True)
        self.c.recover("4")
        self.assert_pair(p.QR)

    def test_corrective_switch_requires_smoke_even_if_docker_healthy(self):
        self.outage_switch()
        deny = self.root / "deny-smoke"
        deny.touch()
        with self.assertRaises(subprocess.CalledProcessError):
            self.c.recover("4")
        with self.assertRaises(RuntimeError):
            self.c.guard(NEW["digest"])
        deny.unlink()
        self.c.recover("5")
        self.assert_pair(NEW)
        self.c.recover("6")
        self.assert_pair(NEW)

    def test_expired_outage_proof_only_recovers_running_target(self):
        self.outage_switch()
        self.auth.side_effect = RuntimeError("expired")
        with self.assertRaisesRegex(RuntimeError, "expired"):
            self.deploy()
        self.c.recover("4")
        self.assert_pair(NEW)
        with self.assertRaisesRegex(RuntimeError, "expired"):
            self.deploy(p.QR, "5")
        self.assert_pair(NEW)

    def test_bad_fix_after_outage_allows_compatible_rollback(self):
        self.outage_switch(bad=True)
        with self.assertRaises(RuntimeError):
            self.deploy()
        for request in ("4", "5"):
            with self.assertRaises(RuntimeError):
                self.c.recover(request)
            self.assertEqual(self.c.container(), p.identity(NEW))
            with self.assertRaises(RuntimeError):
                self.c.guard(NEW["digest"])
        self.rollback()
        self.assert_pair(p.LEGACY)

    def test_neither_healthy_allows_only_authenticated_corrective_change(self):
        self.deploy()
        self.update(health={p.tag(t): "unhealthy" for t in (p.QR, NEW)})
        self.crash(rollback=True)
        with self.assertRaises(RuntimeError):
            self.c.recover("4")
        with patch.object(p, "authenticate", side_effect=RuntimeError("expired")), self.assertRaisesRegex(
                RuntimeError, "expired"):
            self.deploy(request="5")
        self.update(health={p.tag(p.QR): "unhealthy"})
        self.deploy(request="6")
        self.auth.assert_called_with(NEW)
        self.assert_pair(NEW)

    def test_outage_rejects_wrong_container_receipt_and_snapshot(self):
        self.outage_switch()
        self.update(running=p.tag(p.LEGACY))
        with self.assertRaisesRegex(RuntimeError, "unknown recovery container"):
            self.c.recover("4")
        self.update(running=p.tag(NEW))
        history = self.root / "releases.log"
        saved = history.read_text()
        history.write_text(saved.replace(p.tag(NEW), p.tag(p.LEGACY)))
        with self.assertRaisesRegex(RuntimeError, "receipt"):
            self.c.recover("5")
        history.write_text(saved)
        (self.c.store / NEW["digest"] / "manifest.py").write_text("drift")
        with self.assertRaisesRegex(RuntimeError, "corrupt target"):
            self.c.recover("6")
        self.assertTrue(self.c.pending.exists())

    def test_success_receipt_survives_crash_before_controller_commit(self):
        def interrupt(stage):
            if stage == "image":
                raise KeyboardInterrupt
        with patch.object(p, "checkpoint", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            self.deploy()
        self.auth.side_effect = RuntimeError("expired")
        self.c.recover("4")
        self.assert_pair(NEW)
        self.rollback()
        self.assert_pair(p.QR)

    def test_failed_ordinary_restoration_can_exit_to_rollback(self):
        self.crash()
        self.update(health={p.tag(t): "unhealthy" for t in (p.QR, NEW)})
        with self.assertRaises(RuntimeError):
            self.c.recover("4")
        self.assertTrue(p.journal(self.c.pending)["restoring"])
        self.c.recover("5")
        with self.assertRaises(RuntimeError):
            self.c.guard(p.QR["digest"])
        self.rollback()
        self.assert_pair(p.LEGACY)
