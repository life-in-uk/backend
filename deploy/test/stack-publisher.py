"""CI adapter for fake-aws. Only the local image namespace and CI authority are synthetic."""
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ci"))
import publisher as p

root = Path(os.environ["LIFEINUK_DIR"])
repo = os.environ["IMAGE_REPO"]
assert repo == "lifeinuk-citest" and root != p.ROOT
p.tag = lambda pair: repo + ":" + pair["commit"][:12]
p.APP = os.environ["LIFEINUK_PROJECT"] + "-app-1"
os.umask(0o077)
controller = p.Controller(root)
if not controller.state.exists():
    controller.store.mkdir()
    controller.live.mkdir()
    for name in p.FILES:
        (controller.live / name).write_text("# scratch\n")
    revision, image = p.running()
    old = dict(commit=revision, image=image, digest=p.digest(controller.live))
    p.save(controller.state, dict(current=old, previous=None, request="0", action="deploy"))
action, request, *args = sys.argv[1:]
if action == "recover":
    controller.recover(request)
    sys.exit(0)
target = None
if action == "deploy":
    run, artifact, zip_sha, image, runtime, *args = args
    revision, image = p.inspect_image(repo + ":" + args[0][:12])
    target = dict(commit=revision, image=image, digest=p.digest(controller.live))
    p.authenticate = lambda pair: None
controller.change(action, target, args, request)
