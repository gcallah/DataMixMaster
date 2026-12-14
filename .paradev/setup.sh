#!/bin/bash
# Paradev workspace setup: build a per-workspace venv, init submodules,
# and copy untracked local config from the root checkout.
set -euo pipefail

ROOT="${SUPERSET_ROOT_PATH:-${PARADEV_ROOT_PATH:-}}"

# pandas==2.2.2 has no wheels for very new Pythons, so prefer 3.12/3.11.
PY=""
for candidate in python3.12 python3.11 python3; do
    if command -v "$candidate" >/dev/null 2>&1; then PY="$candidate"; break; fi
done
[ -n "$PY" ] || { echo "setup: no python3 found" >&2; exit 1; }
echo "setup: creating .venv with $($PY --version)"

[ -d .venv ] || "$PY" -m venv .venv
.venv/bin/pip install --quiet --upgrade pip
# requirements.txt pulls BackEndCore from https://github.com/gcallah/BackEndCore (public).
.venv/bin/pip install --quiet -r requirements-dev.txt

# Only the public utils submodule; 'web' (ssh) and 'sfa/utils' aren't in the index.
git submodule update --init utils || echo "setup: warning: utils submodule init failed"

# Copy untracked local files (if any) from the root checkout.
if [ -n "$ROOT" ] && [ "$ROOT" != "$PWD" ]; then
    for f in .env .env.local .flaskenv .paradev/config.local.json; do
        if [ -f "$ROOT/$f" ] && [ ! -e "$f" ]; then
            mkdir -p "$(dirname "$f")"
            cp "$ROOT/$f" "$f"
            echo "setup: copied $f from root checkout"
        fi
    done
fi

echo "setup: done. Use the Run button (or 'bash .paradev/run.sh') to start the API server."
