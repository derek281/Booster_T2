#!/usr/bin/env bash
# Read-only discovery. Pass topic names to sample their measured rates.
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
printf 'ROS_DISTRO=%s ROS_DOMAIN_ID=%s RMW_IMPLEMENTATION=%s SDK_DOMAIN=%s\n' \
    "${ROS_DISTRO:-unset}" "${ROS_DOMAIN_ID:-0}" "${RMW_IMPLEMENTATION:-default}" "${BOOSTER_SDK_DOMAIN:-unset}"
ip -brief address
ip route
if [[ -n "${CYCLONEDDS_URI:-}" ]]; then
    printf 'CycloneDDS configuration is set. Inspect its interface and peers locally.\n'
fi
if [[ -d "$root/sdk/booster_robotics_sdk" ]]; then
    printf "Bundled SDK CMake version declaration:\n"
    rg -n "SKBUILD_PROJECT_VERSION" "$root/sdk/booster_robotics_sdk/CMakeLists.txt"
    rg -n 'rt/(low_state|battery_state|odometer_state)' "$root/sdk/booster_robotics_sdk/example" "$root/tools/booster_real_readonly_probe.cpp" || true
fi
timeout 12s ros2 topic list -t
for topic in "$@"; do
    timeout 10s ros2 topic info -v "$topic" || true
    timeout 6s ros2 topic hz "$topic" || true
done
if [[ -n "${T2_BASE_FRAME:-}" && -n "${T2_CAMERA_FRAME:-}" ]]; then
    timeout 6s ros2 run tf2_ros tf2_echo "$T2_BASE_FRAME" "$T2_CAMERA_FRAME" || true
fi
