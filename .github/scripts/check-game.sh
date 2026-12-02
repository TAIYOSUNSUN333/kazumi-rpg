#!/usr/bin/env bash
set -euo pipefail
for js in *.js; do
  [[ $js == playtest-worker.js ]] || node --check "$js"
done
python3 -m http.server 39173 --bind 127.0.0.1 >"${RUNNER_TEMP:-/tmp}/kazumi-test-server.log" 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for _ in {1..20}; do
  if curl -fsS http://127.0.0.1:39173/ -o /dev/null; then break; fi
  sleep .5
done
export KAZUMI_TEST_URL=http://127.0.0.1:39173/
python3 tests/opening_smoke.py
python3 tests/mobile_smoke.py
python3 tests/field_mobile_smoke.py
