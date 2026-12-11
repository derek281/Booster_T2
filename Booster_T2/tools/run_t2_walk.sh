#!/usr/bin/env bash
set -eo pipefail

workspace="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
deploy="${BOOSTER_T2_DEPLOY_DIR:-$workspace/.booster-runtime/booster_deploy}"
python="${BOOSTER_T2_WALK_PYTHON:-$HOME/booster_t2_yolo_venv/bin/python}"
mujoco_python="${BOOSTER_T2_MUJOCO_PYTHON:-$HOME/booster_t2_venv/bin/python}"

if [[ ! -s "$deploy/tasks/locomotion/robots/t2/models/t2_walk.pt" ]]; then
    printf 'Booster Deploy or the T2 walk policy is missing at %s. See Booster_T2/docs/mujoco_walking.md.\n' "$deploy" >&2
    exit 1
fi
if [[ ! -x "$python" ]]; then
    printf 'Python with PyTorch is missing at %s. Set BOOSTER_T2_WALK_PYTHON or see Booster_T2/docs/mujoco_walking.md.\n' "$python" >&2
    exit 1
fi

source /opt/ros/kilted/setup.bash
export PYTHONPATH="$deploy:$workspace/Booster_T2/assets/booster_assets/src${PYTHONPATH:+:$PYTHONPATH}"
if ! "$python" -c 'import mujoco' >/dev/null 2>&1 && [[ -x "$mujoco_python" ]]; then
    mujoco_site="$("$mujoco_python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
    export PYTHONPATH="$mujoco_site:$PYTHONPATH"
fi

if [[ "${1:-}" == --gazebo ]]; then
    shift
    gazebo_runtime="$workspace/Booster_T2/ros2_ws/.gazebo-runtime"
    if [[ -f "$gazebo_runtime/setup.bash" ]]; then
        source "$gazebo_runtime/setup.bash"
    fi
    transport="$(ros2 pkg prefix gz_transport_vendor)/opt/gz_transport_vendor/lib/python"
    messages="$(ros2 pkg prefix gz_msgs_vendor)/opt/gz_msgs_vendor/lib/python"
    export PYTHONPATH="$transport:$messages:$gazebo_runtime/root/usr/lib/python3/dist-packages:$PYTHONPATH"
    exec "$python" "$workspace/Booster_T2/tools/run_t2_gazebo_walk.py" "$@"
fi

exec "$python" "$workspace/Booster_T2/tools/run_t2_walk.py" "$@"
