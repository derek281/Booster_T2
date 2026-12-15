# DASH-ADD-002 Add command-free dashboard observation profile

[Requirement register](../01_COMPLETE_PROJECT_GAP_ANALYSIS.md)

## 8.1 Requirement identification

P0 · REQUIRED. Physical evidence: offline or static test first.

## 8.2 Current implementation

ROS initialization creates command publishers plus action RPC even without requested motion. [Current source or guide](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py)

## 8.3 Missing functionality

The remaining decision is to add command-free dashboard observation profile. The current source evidence above bounds the gap.

## 8.4 Why additional code may be necessary

Apply staged patch B then qualify the response contract and explicit capabilities in the UI.

## 8.5 Determine whether code is necessary

The current behavior needs an explicit staged correction.

## 8.6 Proposed architecture

Keep verified producers authoritative. Locate consumers and enforce the contract before forwarding output. Apply staged patch B then qualify the response contract and explicit capabilities in the UI.

## 8.7 Files to create

No standalone node or package in the current baseline. If the verified contract supplies different data, record proposed file ownership before adding an adapter.

## 8.8 Files to modify

Propose an edit to the cited existing file, as shown in patch B.

## 8.9 Complete proposed source code

Unapplied, verified-context [patch B](../23_PROPOSED_CODE_AND_PATCHES.md). The hunk lists the exact existing and proposed lines. Follow the patch commentary for changed behavior and test limits.

## 8.10 Line-by-line explanation

For a proposed diff, review each changed expression and its side effects in the linked patch. For a configuration-only path, inspect the existing callback body and launch arguments in the [source atlas](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md).

## 8.11 Existing source modification

Propose an edit to the cited existing file, as shown in patch B. Preserve the current profile as a rollback control.

## 8.12 ROS 2 interface definition

Existing ROS Twist/Bool writers and existing action RPC client. No new interface is needed. Observation mode constructs none of these.

## 8.13 Callback execution sequence

Provider sample or lifecycle event → admission and validation → consumer update or degraded status. Record failed validation independently from any physical command acknowledgement.

## 8.14 Configuration requirements

Document the selected profile, ROS domain and optional dependencies. Use only the isolated SIM or mock profile during validation.

## 8.15 Build and installation

Keep the approved overlay intact and test in a versioned alternate overlay. File-only and configuration changes do not require rebuilding unrelated packages. Include new runtime dependencies only after measuring a real gap.

## 8.16 Test procedure

Capture the current behavior, reproduce with a synthetic/recorded fixture, test missing input and recovery, and save logs. No physical test is needed for the first acceptance stage.

## 8.17 Acceptance criteria

In observation mode no command endpoint is advertised and blocked API requests leave no outbound messages.

## 8.18 Rollback and compatibility

Restore the prior reviewed revision and overlay, keeping original calibration and output files. Restart only the owning passive component and recheck input freshness. Keep motion disabled whenever state or ownership is uncertain.
