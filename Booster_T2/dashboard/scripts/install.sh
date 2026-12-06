#!/usr/bin/env bash
# Install dashboard dependencies (backend venv + frontend node_modules).
set -euo pipefail
DASH="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "== Backend (Python venv) =="
# --system-site-packages lets the venv see rclpy from /opt/ros/humble
# when ROS is sourced (ROS mode). Mock mode does not need ROS at all.
python3 -m venv --system-site-packages "$DASH/backend/.venv"
"$DASH/backend/.venv/bin/pip" install --upgrade pip
"$DASH/backend/.venv/bin/pip" install -r "$DASH/backend/requirements-dev.txt"

echo "== Frontend (npm) =="
cd "$DASH/frontend"
if [[ -f package-lock.json ]]; then npm ci; else npm install; fi

echo "Done. Start with: $DASH/scripts/start_dashboard.sh  then open http://127.0.0.1:8000"
