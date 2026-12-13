"""Offline only. Emit the fixed one-time administrator SSM payload, never send it."""
import base64
import hashlib
import json
from pathlib import Path

data = Path("deploy/ci/publisher.py").read_bytes()
sha = hashlib.sha256(data).hexdigest()
print(json.dumps({"commands": [f"""set -eu
umask 077
exec 8>/run/lock/lifeinuk-release.lock
flock -n 8
cd /opt/lifeinuk
test ! -e publisher.py
test ! -L publisher.py
test ! -e publisher-state
tmp=$(mktemp .publisher.XXXXXX)
trap 'rm -f "$tmp"' EXIT
printf '%s' '{base64.b64encode(data).decode()}' | base64 -d > "$tmp"
echo '{sha}  '"$tmp" | sha256sum --check --strict
test "$(stat -c %u:%g:%a "$tmp")" = 0:0:600
mv -T "$tmp" publisher.py
echo '{sha}  publisher.py' | sha256sum --check --strict
"""]}, sort_keys=True))
