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

if [[ ! -f "$frontend/dist/index.html" ]] ||
   [[ -n "$(find "$frontend/src" "$frontend/index.html" "$frontend/package.json" "$frontend/package-lock.json" -newer "$frontend/dist/index.html" -print -quit 2>/dev/null)" ]]; then
  (cd "$frontend" && npm run build)
fi

exec bash "$dash/scripts/start_backend.sh" "$mode"
