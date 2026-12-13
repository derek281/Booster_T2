#!/usr/bin/env bash

# ============================================================
# Booster T2 / Unitree R1 Dashboard Launcher
#
# Usage:
#
#   ./scripts/start_dashboard.sh
#       Start dashboard in MOCK mode.
#
#   ./scripts/start_dashboard.sh --ros
#       Source ROS 2 automatically,
#       start Booster ROS bridge nodes,
#       build frontend when necessary,
#       and start FastAPI.
#
# Browser:
#
#   http://127.0.0.1:8000
#
# IMPORTANT:
#   npm run dev is NOT required.
#   FastAPI serves the production-built frontend.
# ============================================================

set -o pipefail

DASH="$(
    cd "$(dirname "${BASH_SOURCE[0]}")/.." &&
    pwd
)"

PROJECT="$(
    cd "$DASH/.." &&
    pwd
)"

FRONTEND="$DASH/frontend"
ROS_WS="$PROJECT/ros2_ws"

MODE="mock"

if [ "${1:-}" = "--ros" ]; then
    MODE="ros"
fi


echo
echo "============================================================"
echo " BOOSTER T2 / UNITREE R1 DASHBOARD"
echo "============================================================"
echo "dashboard=$DASH"
echo "project=$PROJECT"
echo "mode=$MODE"
echo "============================================================"
echo


# ------------------------------------------------------------
# Check that port 8000 is available.
# ------------------------------------------------------------

if ss -ltn 2>/dev/null | grep -qE '[:.]8000[[:space:]]'; then
    echo "[BLOCKED] TCP port 8000 is already in use."
    echo
    echo "Check the process with:"
    echo
    echo "  ss -ltnp | grep :8000"
    echo
    echo "or:"
    echo
    echo "  lsof -i :8000"
    echo
    echo "Stop the old dashboard/backend first."
    echo

    return 1 2>/dev/null || exit 1
fi


# ------------------------------------------------------------
# ROS mode
# ------------------------------------------------------------

BRIDGE_PID=""
TELEOP_PID=""
ACTIONS_PID=""

if [ "$MODE" = "ros" ]; then

    echo "===== ROS 2 ENVIRONMENT ====="
    ros_distro="${BOOSTER_ROS_DISTRO:-${ROS_DISTRO:-}}"
    if [[ -z "$ros_distro" ]]; then
        ros_distro=humble
        [[ -f /opt/ros/kilted/setup.bash ]] && ros_distro=kilted
    fi
    ros_setup="/opt/ros/$ros_distro/setup.bash"
    ros_install="${BOOSTER_ROS_INSTALL:-$ROS_WS/install}"

    if [ ! -f "$ros_setup" ]; then
        echo "[BLOCKED] ROS 2 $ros_distro setup not found:"
        echo "  $ros_setup"

        return 1 2>/dev/null || exit 1
    fi

    # shellcheck disable=SC1091
    source "$ros_setup" || exit 1

    echo "[PASS] ROS 2 $ros_distro sourced"


    if [ ! -f "$ros_install/setup.bash" ]; then
        echo
        echo "[BLOCKED] Booster ROS 2 workspace is not built."
        echo
        echo "Expected:"
        echo "  $ros_install/setup.bash"
        echo
        echo "Build it once with:"
        echo
        echo "  cd $ROS_WS"
        echo "  source $ros_setup"
        echo "  colcon build --symlink-install"
        echo

        return 1 2>/dev/null || exit 1
    fi

    # shellcheck disable=SC1090
    source "$ros_install/setup.bash" || exit 1

    echo "[PASS] Booster ROS 2 workspace sourced"


    if ! ros2 pkg list 2>/dev/null |
         grep -qx 'booster_t2_ros_bridge'
    then
        echo
        echo "[BLOCKED] ROS package booster_t2_ros_bridge not found."
        echo
        echo "Rebuild the workspace:"
        echo
        echo "  cd $ROS_WS"
        echo "  source $ros_setup"
        echo "  colcon build --symlink-install"
        echo "  source install/setup.bash"
        echo

        return 1 2>/dev/null || exit 1
    fi

    echo "[PASS] booster_t2_ros_bridge package available"


    # --------------------------------------------------------
    # Start status bridge only if one is not already running.
    # --------------------------------------------------------

    if pgrep -f \
        'booster_t2_ros_bridge.*booster_t2_bridge_node' \
        >/dev/null 2>&1
    then
        echo "[INFO] booster_t2_bridge_node already running"
    else
        echo "[START] booster_t2_bridge_node"

        ros2 run \
            booster_t2_ros_bridge \
            booster_t2_bridge_node &

        BRIDGE_PID=$!

        sleep 1

        if ! kill -0 "$BRIDGE_PID" 2>/dev/null; then
            echo "[BLOCKED] booster_t2_bridge_node failed to start"

            return 1 2>/dev/null || exit 1
        fi

        echo "[PASS] booster_t2_bridge_node PID=$BRIDGE_PID"
    fi


    # --------------------------------------------------------
    # Start teleop bridge only if one is not already running.
    # --------------------------------------------------------

    if pgrep -f \
        'booster_t2_ros_bridge.*booster_t2_teleop_node' \
        >/dev/null 2>&1
    then
        echo "[INFO] booster_t2_teleop_node already running"
    else
        echo "[START] booster_t2_teleop_node"

        ros2 run \
            booster_t2_ros_bridge \
            booster_t2_teleop_node --ros-args \
            -p sdk_backend_enabled:=true \
            -p physical_execution_enabled:=true \
            -p sdk_domain_id:="${BOOSTER_SDK_DOMAIN:-0}" \
            -p sdk_network_interface:="${BOOSTER_IFACE:-eth0}" &

        TELEOP_PID=$!

        sleep 1

        if ! kill -0 "$TELEOP_PID" 2>/dev/null; then
            echo "[BLOCKED] booster_t2_teleop_node failed to start"

            if [ -n "$BRIDGE_PID" ]; then
                kill "$BRIDGE_PID" 2>/dev/null || true
            fi

            return 1 2>/dev/null || exit 1
        fi

        echo "[PASS] booster_t2_teleop_node PID=$TELEOP_PID"
    fi


    # Motion buttons use a separate SDK bridge; ROS and SDK domains may differ.
    if pgrep -f 'booster_t2_ros_bridge.*booster_t2_actions_node' >/dev/null 2>&1; then
        echo "[INFO] booster_t2_actions_node already running"
    else
        echo "[START] Booster SDK action bridge"
        ros2 run booster_t2_ros_bridge booster_t2_actions_node --ros-args \
            -p sdk_domain_id:="${BOOSTER_SDK_DOMAIN:-0}" \
            -p sdk_network_interface:="${BOOSTER_IFACE:-eth0}" &
        ACTIONS_PID=$!
        sleep 1
        if ! kill -0 "$ACTIONS_PID" 2>/dev/null; then
            echo "[BLOCKED] SDK action bridge failed; check BOOSTER_IFACE and rebuild booster_t2_ros_bridge"
            [ -z "$TELEOP_PID" ] || kill "$TELEOP_PID" 2>/dev/null
            [ -z "$BRIDGE_PID" ] || kill "$BRIDGE_PID" 2>/dev/null
            return 1 2>/dev/null || exit 1
        fi
    fi

    echo
    echo "===== ROS 2 STATUS ====="

    ros2 node list 2>/dev/null |
        grep -E \
        'booster_t2_bridge|booster_t2_teleop' \
        || true

    echo
fi


# ------------------------------------------------------------
# Build React production frontend.
#
# This does NOT start Vite.
# npm run dev is NOT used.
# ------------------------------------------------------------

echo "===== FRONTEND ====="

NEED_BUILD=false

if [ ! -f "$FRONTEND/dist/index.html" ]; then
    NEED_BUILD=true
else
    NEWER_FILE="$(
        find \
            "$FRONTEND/src" \
            "$FRONTEND/index.html" \
            "$FRONTEND/package.json" \
            -newer "$FRONTEND/dist/index.html" \
            -print \
            -quit \
            2>/dev/null
    )"

    if [ -n "$NEWER_FILE" ]; then
        NEED_BUILD=true
    fi
fi


if [ "$NEED_BUILD" = true ]; then

    echo "[BUILD] React production frontend"

    (
        cd "$FRONTEND" &&
        npm run build
    )

    FRONTEND_RC=$?

    if [ "$FRONTEND_RC" -ne 0 ]; then
        echo
        echo "[BLOCKED] Frontend build failed."
        echo "frontend_build_rc=$FRONTEND_RC"

        if [ -n "$ACTIONS_PID" ]; then
            kill "$ACTIONS_PID" 2>/dev/null || true
        fi

        if [ -n "$BRIDGE_PID" ]; then
            kill "$BRIDGE_PID" 2>/dev/null || true
        fi

        if [ -n "$TELEOP_PID" ]; then
            kill "$TELEOP_PID" 2>/dev/null || true
        fi

        return 1 2>/dev/null || exit 1
    fi

    echo "[PASS] frontend build complete"

else

    echo "[PASS] Existing frontend/dist is current"

fi


# ------------------------------------------------------------
# Cleanup ROS nodes started by this launcher.
# Existing external nodes are not touched.
# ------------------------------------------------------------

cleanup()
{
    echo
    echo "============================================================"
    echo " DASHBOARD SHUTDOWN"
    echo "============================================================"

    if [ -n "$ACTIONS_PID" ]; then
        echo "[STOP] booster_t2_actions_node PID=$ACTIONS_PID"
        kill "$ACTIONS_PID" 2>/dev/null || true
        wait "$ACTIONS_PID" 2>/dev/null || true
    fi

    if [ -n "$TELEOP_PID" ]; then
        echo "[STOP] booster_t2_teleop_node PID=$TELEOP_PID"
        kill "$TELEOP_PID" 2>/dev/null || true
        wait "$TELEOP_PID" 2>/dev/null || true
    fi

    if [ -n "$BRIDGE_PID" ]; then
        echo "[STOP] booster_t2_bridge_node PID=$BRIDGE_PID"
        kill "$BRIDGE_PID" 2>/dev/null || true
        wait "$BRIDGE_PID" 2>/dev/null || true
    fi
}

trap cleanup INT TERM EXIT


# ------------------------------------------------------------
# Start FastAPI backend.
# ------------------------------------------------------------

echo
echo "===== DASHBOARD BACKEND ====="
echo
echo "mode=$MODE"
echo
echo "Open:"
echo
echo "  http://127.0.0.1:8000"
echo
echo "API documentation:"
echo
echo "  http://127.0.0.1:8000/docs"
echo
echo "Press Ctrl+C to stop."
echo
echo "============================================================"
echo


"$DASH/scripts/start_backend.sh" \
    $( [ "$MODE" = "ros" ] && printf '%s' '--ros' )

BACKEND_RC=$?

echo
echo "backend_rc=$BACKEND_RC"

trap - INT TERM EXIT
cleanup

return "$BACKEND_RC" 2>/dev/null || true
