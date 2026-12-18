#!/usr/bin/env bash
# Run dashboard face recognition from a ROS camera or the local demo video.
set -eo pipefail
project="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
workspace="$project/ros2_ws"
mode="${1:---demo}"
assets="$HOME/.local/share/booster_t2"
demo="$assets/face_video_demo"
export DASHBOARD_PORT="${DASHBOARD_PORT:-8004}"
export DASHBOARD_PERCEPTION_PYTHON="${DASHBOARD_PERCEPTION_PYTHON:-$HOME/booster_t2_ocr_venv/bin/python}"
export DASHBOARD_PERCEPTION_MODELS="${DASHBOARD_PERCEPTION_MODELS:-$assets/models}"
export DASHBOARD_CAMERA_TOPICS="${DASHBOARD_CAMERA_TOPICS:-/boostercamera/head/rgb}"
source "/opt/ros/${BOOSTER_ROS_DISTRO:-kilted}/setup.bash"

case "$mode" in
    --demo)
        export ROS_DOMAIN_ID="${FACE_DEMO_DOMAIN_ID:-204}"
        export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
        export DASHBOARD_DATA_DIR="${DASHBOARD_DATA_DIR:-$demo/dashboard-data}"
        export DASHBOARD_PERCEPTION_FACES="${DASHBOARD_PERCEPTION_FACES:-$demo/gallery}"
        export BOOSTER_ROS_INSTALL="$workspace/install"
        ;;
    --camera)
        export BOOSTER_ROS_INSTALL="${BOOSTER_ROS_INSTALL:-$workspace/install-physical}"
        ;;
    *) printf 'Usage: %s [--demo|--camera]\n' "$0" >&2; exit 2 ;;
esac

"$DASHBOARD_PERCEPTION_PYTHON" -c 'import cv2; assert hasattr(cv2, "FaceDetectorYN") and hasattr(cv2, "FaceRecognizerSF")'
source "$BOOSTER_ROS_INSTALL/local_setup.bash"
camera_pid=
dashboard_pid=
cleanup() {
    trap - EXIT INT TERM
    if [[ -n "$dashboard_pid" ]]; then kill -TERM "$dashboard_pid" 2>/dev/null || true; fi
    if [[ -n "$camera_pid" ]]; then kill -INT "$camera_pid" 2>/dev/null || true; fi
    wait || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

if [[ "$mode" == --demo ]]; then
    camera="$(ros2 pkg prefix booster_t2_perception)/lib/booster_t2_perception/extended_camera_node"
    env --default-signal=INT "$DASHBOARD_PERCEPTION_PYTHON" "$camera" --ros-args \
        -p mode:=video -p "source:=$demo/face-playback-5s.mp4" \
        -p "image_topic:=$DASHBOARD_CAMERA_TOPICS" -p width:=360 -p height:=640 -p fps:=25.0 &
    camera_pid=$!
    bash "$project/dashboard/scripts/start_dashboard.sh" --simulation-ros &
else
    bash "$project/dashboard/scripts/start_dashboard.sh" --ros &
fi
dashboard_pid=$!
if [[ -n "$camera_pid" ]]; then
    wait -n "$camera_pid" "$dashboard_pid"
else
    wait "$dashboard_pid"
fi
