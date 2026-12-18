#!/usr/bin/env bash
# Serve the built UI and API from one loopback address. This launcher owns only the backend.
set -euo pipefail
dash="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
frontend="$dash/frontend"
mode="${1:---simulation}"
case "$mode" in
  --demo|--simulation|--simulation-ros|--ros|--ros-control) ;;
  *) echo "Usage: $0 [--demo|--simulation|--simulation-ros|--ros|--ros-control]" >&2; exit 2 ;;
esac
if [[ $# -gt 1 ]]; then
  echo "Pass exactly one dashboard profile." >&2
  exit 2
fi

if [[ "${DASHBOARD_USE_PREBUILT:-0}" == 1 ]]; then
  if [[ ! -f "$frontend/dist/index.html" ]]; then
    echo "Missing prebuilt frontend at $frontend/dist/index.html. Transfer dist/ from staging." >&2
    exit 1
  fi
elif [[ ! -f "$frontend/dist/index.html" ]] ||
   [[ -n "$(find "$frontend/src" "$frontend/index.html" "$frontend/package.json" "$frontend/package-lock.json" -newer "$frontend/dist/index.html" -print -quit 2>/dev/null)" ]]; then
  bundled_node="$(cd "$dash/../.." && pwd)/.booster-runtime/dashboard-node"
  if [[ -x "$bundled_node/bin/node" && -f "$bundled_node/npm/bin/npm-cli.js" ]]; then
    export PATH="$bundled_node/bin:$PATH"
    npm_command=(node "$bundled_node/npm/bin/npm-cli.js")
    if [[ ! -d "$frontend/node_modules" && -d "$bundled_node/npm-cache" ]]; then
      (cd "$frontend" && "${npm_command[@]}" ci --offline --cache "$bundled_node/npm-cache" --no-audit)
    fi
  else
    npm_command=(npm)
  fi
  (cd "$frontend" && "${npm_command[@]}" run build)
fi

exec bash "$dash/scripts/start_backend.sh" "$mode"
