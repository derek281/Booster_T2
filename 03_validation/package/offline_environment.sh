#!/usr/bin/env bash

set -e
set -o pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

export PROJECT_ROOT

export ROS_LOCALHOST_ONLY=1
export ROS_DOMAIN_ID=91

export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True

unshare --user --map-root-user --net bash -c '

    set -e

    ip link set lo up

    source /opt/ros/humble/setup.bash

    source "$PROJECT_ROOT/perception_ws/install/setup.bash"

    cd "$PROJECT_ROOT"

    echo
    echo "=========================================="
    echo " BOOSTER T2 OFFLINE ENVIRONMENT"
    echo "=========================================="

    echo
    echo "===== NETWORK NAMESPACE ====="

    readlink /proc/self/ns/net

    echo
    echo "===== NETWORK INTERFACES ====="

    ip -br addr

    echo
    echo "===== IPv4 ROUTING TABLE ====="

    ip route show

    echo
    echo "===== IPv6 ROUTING TABLE ====="

    ip -6 route show

    echo
    echo "===== ROS 2 CONFIGURATION ====="

    echo "ROS_DISTRO=$ROS_DISTRO"
    echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
    echo "ROS_LOCALHOST_ONLY=$ROS_LOCALHOST_ONLY"

    echo
    echo "===== PYTHON ENVIRONMENT ====="

    python3 --version

    echo
    echo "[READY] Isolated offline environment"

    export PS1="(booster-offline) \w \$ "

    exec bash --noprofile --norc
'
