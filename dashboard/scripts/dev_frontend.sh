#!/usr/bin/env bash
# OPTIONAL, for UI development only: Vite dev server with hot reload at
# http://127.0.0.1:5173 (this computer only). Requires the backend running.
# For normal use, run scripts/start_dashboard.sh instead.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../frontend"
exec npx vite
