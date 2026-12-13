#!/usr/bin/env bash
# Only on ephemeral GitHub runners. Never uses a host stack, database or credentials.
set -euo pipefail
[[ ${GITHUB_ACTIONS:-} == true && ${RUNNER_ENVIRONMENT:-} == github-hosted ]]
unset DOCKER_CONTEXT DOCKER_HOST COMPOSE_FILE COMPOSE_PROJECT_NAME
export DOCKER_HOST=unix:///var/run/docker.sock
export APP_IMAGE=${1:?tested image tag}
commit=${2:?image commit}
[[ $commit =~ ^[a-f0-9]{40}$ && $APP_IMAGE == "lifeinuk-backend:${commit:0:12}" ]]
[[ $(docker image inspect -f '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$APP_IMAGE") == "$commit" ]]
slug=flight-delays-cancellations-compensation
work=$(mktemp -d)
guide="$work/zh-CN.json"
git show "1254e91a66a21a00ececa42fb8b737c6404eb621:docs/editorial/travel-guides/$slug/zh-CN.json" > "$guide"
chmod 644 "$guide"
echo "d219a31c65a5f61b5d193f8cd0c164a55dbbe84ce5d02b66f30116ea89f96179  $guide" | sha256sum -c -
project="g3-$(openssl rand -hex 10)"
git archive "$commit" deploy/compose.yml deploy/db | tar -x -C "$work"
mkdir "$work/etc" "$work/backups"
export LIFEINUK_ETC="$work/etc" LIFEINUK_BACKUPS="$work/backups" LIFEINUK_APP_BIND=127.0.0.1:18080
umask 077
pw=$(openssl rand -hex 32)
printf 'POSTGRES_PASSWORD=%s\nAPP_DB_PASSWORD=%s\n' "$(openssl rand -hex 32)" "$pw" > "$work/etc/db.env"
printf 'DB_PASSWORD=%s\nLIFE_IN_UK_PUBLIC_BASE_URL=https://rehearsal.invalid\n' "$pw" > "$work/etc/backend.env"
touch "$work/etc/proxy.env"
dc=(docker compose --env-file /dev/null -p "$project" -f "$work/deploy/compose.yml")
cleanup() {
  "${dc[@]}" down -v --remove-orphans || exit 1
  rm -rf -- "$work"
}
trap cleanup EXIT
"${dc[@]}" up -d --wait --wait-timeout 240 db app
base=http://127.0.0.1:18080
url="$base/api/guides/$slug"
status() { test "$(curl -sS --max-time 10 -o /dev/null -w '%{http_code}' "$url")" = "$1"; }
sitemap() { curl -fsS --max-time 10 "$base/sitemap.xml" > "$work/$1"; }
op() {
  local expected=$1 cid
  shift
  cid=$("${dc[@]}" run --no-deps -d -e LIFE_IN_UK_OPERATOR=g3-rehearsal \
    -v "${guide}:/guide.json:ro" app "$@")
  for _ in {1..120}; do
    docker logs "$cid" > "$work/log" 2>&1
    if grep -Eq "$expected" "$work/log"; then
      grep -E "$expected" "$work/log"
      docker rm -f "$cid" >/dev/null
      return
    fi
    if [[ $(docker inspect -f '{{.State.Running}}' "$cid") == false ]]; then
      docker logs "$cid" > "$work/log" 2>&1
      grep -E "$expected" "$work/log" || break
      docker rm "$cid" >/dev/null
      return
    fi
    sleep 2
  done
  echo "Missing result: $expected"
  grep -E 'Exception:|Refused:|ERROR|Blocking failures|RESULT:' "$work/log" | tail -10 || true
  return 1
}
sitemap before
status 404
op 'Guide workflow activation true' --guide-activate --confirm
op 'revision CREATED' --guide-revision-create=/guide.json --ai-assisted
revision=$(grep -oE 'revision CREATED [0-9a-f-]{36}' "$work/log" | awk '{print $3}')
digest=$(grep -oE 'digest [0-9a-f]{64}' "$work/log" | awk '{print $2}')
op 'RESULT: NO BLOCKING FAILURES' --guide-check="$revision"
grep -Fq 'Blocking failures (0)' "$work/log"
publish=(--guide-publish="$revision" --expect-digest="$digest" --expect-current=none --checklist=standard-v1 --verified-on=2026-12-11 --confirm)
op 'PUBLISHED publication' "${publish[@]}"
pub=$(grep -oE 'PUBLISHED publication [0-9a-f-]{36}' "$work/log" | awk '{print $3}')
status 200
curl -fsSI "$url" | grep -i '^cache-control:.*no-store'
op 'Refused: STALE_CURRENT:' --guide-withdraw="$slug" --expect-current=00000000-0000-0000-0000-000000000000 --reason=stale
status 200
op "WITHDRAWN publication $pub" --guide-withdraw="$slug" --expect-current="$pub" --reason=rehearsal
status 404
sitemap after
cmp "$work/before" "$work/after"
op 'Refused: ALREADY_USED:' "${publish[@]}"
status 404
op 'Guide workflow integrity activated true' --guide-verify
echo "REHEARSAL PASS commit=$commit image=$(docker image inspect -f '{{.Id}}' "$APP_IMAGE")"
