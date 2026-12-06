#!/usr/bin/env bash

set -e
set -o pipefail

if [[ $# -lt 3 ]]; then

    echo "Usage: $0 {ocr|yolo} DOMAIN_ID PYTHON"

    exit 2

fi

MODE="$1"
DOMAIN_ID="$2"
PYTHON="$3"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

case "$MODE" in

    ocr)
        TARGET="$ROOT/03_validation/package/offline_process_supervisor.py"
        ;;

    yolo)
        TARGET="$ROOT/03_validation/yolo/verify_production_yolo.py"
        ;;

    *)
        echo "[FAIL] Unknown production mode: $MODE"
        exit 2
        ;;

esac

test -s "$TARGET"

cd "$ROOT"

exec unshare \
    --user \
    --map-root-user \
    --net \
    --ipc \
    --pid \
    --fork \
    --mount-proc \
    --kill-child \
    bash -c '
        set -e
        set -o pipefail

        ip link set lo up

        unset http_proxy https_proxy all_proxy
        unset HTTP_PROXY HTTPS_PROXY ALL_PROXY
        unset no_proxy NO_PROXY

        export ROS_DOMAIN_ID="$1"
        export ROS_LOCALHOST_ONLY=1

        export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
        export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
        export PYTHONUNBUFFERED=1
        export YOLO_OFFLINE=true

        echo "===== PRODUCTION NETWORK ISOLATION ====="

        readlink /proc/self/ns/net

        ip -br addr
        ip route show
        ip -6 route show

        "$2" -c "
import socket

interfaces = {
    name for _, name in socket.if_nameindex()
}

assert interfaces == {\"lo\"}, interfaces

print(\"[PASS] Production loopback-only network\")
"

        test -z "$(ip route show)"
        test -z "$(ip -6 route show default)"

        echo "[PASS] Production network isolation"

        echo "ROS_DOMAIN_ID: $ROS_DOMAIN_ID"

        "$2" -u "$3"

    ' production "$DOMAIN_ID" "$PYTHON" "$TARGET"
