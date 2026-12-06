#!/usr/bin/env bash

set -e
set -o pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

export PROJECT_ROOT

unshare --user --map-root-user --net --ipc bash -c '

    set -e

    ip link set lo up

    unset http_proxy https_proxy all_proxy
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY

    export ROS_DOMAIN_ID=91
    export ROS_LOCALHOST_ONLY=1

    export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True

    source /opt/ros/humble/setup.bash

    source "$PROJECT_ROOT/perception_ws/install/setup.bash"

    cd "$PROJECT_ROOT"

    echo "===== NETWORK ISOLATION ====="

    readlink /proc/self/ns/net

    ip -br addr

    ip route show

    ip -6 route show

    python3 -c "import socket; assert {name for _, name in socket.if_nameindex()} == {\"lo\"}"

    test -z "$(ip route show)"

    test -z "$(ip -6 route show default)"

    echo "[PASS] Network isolation"

    echo "===== ROS 2 ENVIRONMENT ====="

    echo "ROS_DISTRO=$ROS_DISTRO"
    echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
    echo "ROS_LOCALHOST_ONLY=$ROS_LOCALHOST_ONLY"

    exec python3 -u \
        03_validation/package/offline_process_supervisor.py
'
