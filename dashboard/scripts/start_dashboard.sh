#!/usr/bin/env bash
# Build the UI if needed, then run the dashboard (UI + API) on this computer.
# Open http://127.0.0.1:8000 in Chrome or Firefox on this computer.
#
#   scripts/start_dashboard.sh          # mock mode
#   scripts/start_dashboard.sh --ros    # ROS 2 mode
set -eo pipefail
DASH="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FRONTEND="$DASH/frontend"

# Rebuild when dist is missing or any frontend source is newer than it.
if [[ ! -f "$FRONTEND/dist/index.html" ]] || \
   [[ -n "$(find "$FRONTEND/src" "$FRONTEND/index.html" "$FRONTEND/package.json" -newer "$FRONTEND/dist/index.html" -print -quit)" ]]; then
  echo "Building frontend..."
  (cd "$FRONTEND" && npm run build)
fi

exec "$DASH/scripts/start_backend.sh" "$@"
