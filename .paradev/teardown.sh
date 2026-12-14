#!/bin/bash
# Paradev workspace teardown: stop the dev server started by run.sh, if any.
# Setup itself starts no background processes.
pidfile=.paradev/server.pid
if [ -f "$pidfile" ]; then
    pid=$(cat "$pidfile")
    if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null \
        && ps -p "$pid" -o command= | grep -q flask; then
        echo "teardown: stopping API server (pid $pid)"
        kill "$pid" 2>/dev/null || true
    fi
    rm -f "$pidfile"
fi
exit 0
