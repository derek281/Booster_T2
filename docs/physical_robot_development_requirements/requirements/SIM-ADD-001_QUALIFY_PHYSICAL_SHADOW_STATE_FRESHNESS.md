# SIM-ADD-001 Qualify physical SHADOW state freshness

[Requirement register](../01_COMPLETE_PROJECT_GAP_ANALYSIS.md)

## 8.1 Requirement identification

P0 · PARTIALLY IMPLEMENTED. Physical evidence: required.

## 8.2 Current implementation

Existing JSON capture and comparison use receipt freshness in SHADOW. [Current source or guide](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py)

## 8.3 Missing functionality

The remaining decision is to qualify physical SHADOW state freshness. The current source evidence above bounds the gap.

## 8.4 Why additional code may be necessary

Apply proposed D in staging for source-age validation, then measure hardware clock relation and source identity.

## 8.5 Determine whether code is necessary

The current behavior needs an explicit staged correction.

## 8.6 Proposed architecture

Keep verified producers authoritative. Locate consumers and enforce the contract before forwarding output. Apply proposed D in staging for source-age validation, then measure hardware clock relation and source identity.

## 8.7 Files to create

No standalone node or package in the current baseline. If the verified contract supplies different data, record proposed file ownership before adding an adapter.

## 8.8 Files to modify

Propose an edit to the cited existing file, as shown in patch D.

## 8.9 Complete proposed source code

Unapplied, verified-context [patch D](../23_PROPOSED_CODE_AND_PATCHES.md). The hunk lists the exact existing and proposed lines. Follow the patch commentary for changed behavior and test limits.

## 8.10 Line-by-line explanation

For a proposed diff, review each changed expression and its side effects in the linked patch. For a configuration-only path, inspect the existing callback body and launch arguments in the [source atlas](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md).

## 8.11 Existing source modification

Propose an edit to the cited existing file, as shown in patch D. Preserve the current profile as a rollback control.

## 8.12 ROS 2 interface definition

Configured JointState and the existing /sim2real/preview/joint_states and status interfaces.

## 8.13 Callback execution sequence

Provider sample or lifecycle event → admission and validation → consumer update or degraded status. Record failed validation independently from any physical command acknowledgement.

## 8.14 Configuration requirements

Document the selected profile, ROS domain and optional dependencies. Use the observed robot firmware and measured frame/clock data.

## 8.15 Build and installation

Keep the approved overlay intact and test in a versioned alternate overlay. File-only and configuration changes do not require rebuilding unrelated packages. Include new runtime dependencies only after measuring a real gap.

## 8.16 Test procedure

Capture the current behavior, reproduce with a synthetic/recorded fixture, test missing input and recovery, and save logs. Repeat only under the approved stationary hardware procedure once prerequisites are met.

## 8.17 Acceptance criteria

Future and stale fixture stamps fail closed, valid ordered feedback can preview.

## 8.18 Rollback and compatibility

Restore the prior reviewed revision and overlay, keeping original calibration and output files. Restart only the owning passive component and recheck input freshness. Keep motion disabled whenever state or ownership is uncertain.
