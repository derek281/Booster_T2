# TF-ADD-001 Calibrate stamped head and optical TF

[Requirement register](../01_COMPLETE_PROJECT_GAP_ANALYSIS.md)

## 8.1 Requirement identification

P0 · REQUIRES HARDWARE VERIFICATION. Physical evidence: required.

## 8.2 Current implementation

Simulation head geometry exists. Physical camera mounting, frames and timestamped joints are unverified. [Current source or guide](../../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf)

## 8.3 Missing functionality

The remaining decision is to calibrate stamped head and optical TF. The current source evidence above bounds the gap.

## 8.4 Why additional code may be necessary

Use native TF if authoritative. Otherwise generate one calibrated robot_state_publisher chain from measured joints; do not reuse simulator extrinsics.

## 8.5 Determine whether code is necessary

Try the existing supported source/profile first. Add new code only if the acceptance condition cannot be met by configuration, existing SDK or standard ROS components.

## 8.6 Proposed architecture

Keep verified producers authoritative. Locate consumers and enforce the contract before forwarding output. Use native TF if authoritative. Otherwise generate one calibrated robot_state_publisher chain from measured joints; do not reuse simulator extrinsics.

## 8.7 Files to create

No standalone node or package in the current baseline. If the verified contract supplies different data, record proposed file ownership before adding an adapter.

## 8.8 Files to modify

No immediate edits. Review the measured boundary and select the smallest supported change.

## 8.9 Complete proposed source code

Use the existing path identified above and the acceptance test below. A production source file is not justified until the specified data or authority boundary is measured.

## 8.10 Line-by-line explanation

For a proposed diff, review each changed expression and its side effects in the linked patch. For a configuration-only path, inspect the existing callback body and launch arguments in the [source atlas](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md).

## 8.11 Existing source modification

No immediate edits. Review the measured boundary and select the smallest supported change. Preserve the current profile as a rollback control.

## 8.12 ROS 2 interface definition

Reuse existing topic, service and action contracts. Capture actual topic names, types, QoS, frames and producer/consumer identities before defining an additional interface.

## 8.13 Callback execution sequence

Provider sample or lifecycle event → admission and validation → consumer update or degraded status. Record failed validation independently from any physical command acknowledgement.

## 8.14 Configuration requirements

Document the selected profile, ROS domain and optional dependencies. Use the observed robot firmware and measured frame/clock data.

## 8.15 Build and installation

Keep the approved overlay intact and test in a versioned alternate overlay. File-only and configuration changes do not require rebuilding unrelated packages. Include new runtime dependencies only after measuring a real gap.

## 8.16 Test procedure

Capture the current behavior, reproduce with a synthetic/recorded fixture, test missing input and recovery, and save logs. Repeat only under the approved stationary hardware procedure once prerequisites are met.

## 8.17 Acceptance criteria

A stationary textured target remains geometrically stable through an approved head-data replay.

## 8.18 Rollback and compatibility

Restore the prior reviewed revision and overlay, keeping original calibration and output files. Restart only the owning passive component and recheck input freshness. Keep motion disabled whenever state or ownership is uncertain.
