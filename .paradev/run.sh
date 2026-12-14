#!/bin/bash
# Paradev run command: start the Flask API server (like local.sh) on a
# free port so parallel workspaces don't collide on 8000.
# Usage: bash .paradev/run.sh [local]   ('local' = use local MongoDB, like all_local.sh)
set -euo pipefail

[ -x .venv/bin/flask ] || { echo "run: .venv missing; run 'bash .paradev/setup.sh' first" >&2; exit 1; }
source .venv/bin/activate

port_busy() { lsof -nP -iTCP:"$1" -sTCP:LISTEN >/dev/null 2>&1; }

# Start from PORT if given, else a stable per-workspace offset from 8000,
# then probe upward until a free port is found.
if [ -n "${PORT:-}" ]; then
    start="$PORT"
else
    name="${SUPERSET_WORKSPACE_NAME:-${PARADEV_WORKSPACE_NAME:-$(basename "$PWD")}}"
    offset=$(( $(printf '%s' "$name" | cksum | cut -d' ' -f1) % 100 ))
    start=$(( 8000 + offset ))
fi
port="$start"
while port_busy "$port"; do port=$(( port + 1 )); done

# Point everything at THIS workspace, not the root checkout from the login env.
export KOUKOU_HOME="$PWD"
export PROJ_DIR="$PWD"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
if [ "${1:-}" = "local" ]; then export LOCAL_MONGO=1; else export LOCAL_MONGO=; fi
export FLASK_ENV=development
export DEBUG=1
export HOST=127.0.0.1
export PORT="$port"
export MAIL_METHOD=api

echo "$$" > .paradev/server.pid
echo "run: API server at http://$HOST:$PORT/"
exec flask --app api_server.endpoints run --host "$HOST" --port "$PORT"
