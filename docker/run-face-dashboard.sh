#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if ! docker info >/dev/null 2>&1; then
  echo 'Run this script from a WSL terminal with Docker access, for example: sudo ./docker/run-face-dashboard.sh' >&2
  exit 1
fi
docker compose up -d --force-recreate dev
docker compose exec -d dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception fake_camera.launch.py'
docker compose exec -d dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && cd /workspace/Booster_T2/dashboard/backend && /opt/dashboard/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000'
echo 'Open http://127.0.0.1:8000, select Booster T2, open Perception, and enable Face Names.'
