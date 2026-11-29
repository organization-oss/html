#!/usr/bin/env bash
set -euo pipefail
ROOT="${CI_PROJECT_DIR:-$(git rev-parse --show-toplevel)}"
cd "$ROOT"
"$ROOT/infra/scripts/ci/validate-repo.sh" --root "$ROOT"
"$ROOT/infra/scripts/ci/check-size.sh" --root "$ROOT"
python3 scripts/validate.py --root .
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python3 scripts/build.py --root . --out "$tmp/dist"
python3 - "$tmp/dist/manifest.json" <<'PY'
import json, sys
data = json.load(open(sys.argv[1]))
assert data["files"], "empty manifest"
print(f"manifest ok: {len(data['files'])} files")
PY
echo "html checks ok"
