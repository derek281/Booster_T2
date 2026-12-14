#!/usr/bin/env bash
# Read-only inventory for the native Kilted onboard mapping deployment.
set -eo pipefail

os_id="$(. /etc/os-release && printf '%s' "$ID")"
os_release="$(. /etc/os-release && printf '%s' "$VERSION_ID")"
arch="$(dpkg --print-architecture)"
printf 'OS: %s %s\nDebian architecture: %s\n' "$os_id" "$os_release" "$arch"
uname -m
python3 --version
printf 'Installed ROS distributions:\n'
if [[ -d /opt/ros ]]; then
    ls -1 /opt/ros
fi
df -h "$HOME"

if [[ "$arch" != arm64 || "$os_id" != ubuntu || "$os_release" != 24.04 ]]; then
    printf 'Target differs from the Ubuntu 24.04 ARM64 Kilted bundle.\n' >&2
    exit 1
fi
if [[ ! -r /opt/ros/kilted/setup.bash ]]; then
    printf 'ROS 2 Kilted setup is missing. Inspect the offline dependencies first.\n' >&2
    exit 1
fi
if [[ -n "${ROS_DISTRO:-}" && "$ROS_DISTRO" != kilted ]]; then
    printf 'Start from a terminal without a different ROS distribution sourced.\n' >&2
    exit 1
fi

source /opt/ros/kilted/setup.bash
status=0
if ! command -v colcon; then
    printf 'MISSING build tool: colcon\n' >&2
    status=1
fi
for pkg in rclpy launch_ros cv_bridge tf2_ros robot_state_publisher \
           rtabmap_launch rtabmap_slam rtabmap_sync rtabmap_odom rtabmap_util; do
    if prefix="$(ros2 pkg prefix "$pkg" 2>/dev/null)"; then
        printf 'FOUND %s %s\n' "$pkg" "$prefix"
    else
        printf 'MISSING ROS package: %s\n' "$pkg" >&2
        status=1
    fi
done
exit "$status"
