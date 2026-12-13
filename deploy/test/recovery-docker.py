#!/usr/bin/env python3
"""Docker process double for test_recovery.py. Only reads the test's scratch state."""
import json
import os
from pathlib import Path
import sys
import zipfile

root = Path(os.environ["LIFEINUK_DIR"])
state = root / "docker.json"
data = json.loads(state.read_text())
args = sys.argv[1:]
cmd = " ".join(args)
tag = data["running"]
health = data["health"].get(tag, "healthy")
images = data["images"]

if args[0] == "compose":
    if " up " in cmd:
        data["running"], = [s[10:] for s in (root / ".env").read_text().splitlines()
                            if s.startswith("APP_IMAGE=")]
        data["health"].update(data.pop("fail_switch", {}))
        state.write_text(json.dumps(data))
    elif " exec " in cmd:
        print(data["flyway"])
    elif " ps " in cmd and (" db" in cmd or health != "missing"):
        print("container")
elif args[0] == "ps":
    if health != "missing":
        print("app")
elif args[0] == "inspect" and "--type" in args:
    if args[args.index("--type") + 1] == "container":
        if health == "missing":
            sys.exit(1)
        print(*images[tag], health)
    else:
        print(*images[args[-1]], "healthy")
elif args[0] == "inspect":
    if "RestartCount" in cmd:
        print(5 if health == "starting" else 0)
    else:
        print(health)
elif args[:2] == ["image", "inspect"]:
    rev, image = images[args[-1]]
    print(rev if "revision" in cmd else image)
elif args[0] == "create":
    print("scratch")
elif args[0] == "cp":
    with zipfile.ZipFile(args[-1], "w") as jar:
        jar.writestr("BOOT-INF/classes/db/migration/V19__test.sql", "")
elif args[0] not in ("rm", "image"):
    raise AssertionError(args)
