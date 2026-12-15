# SAFE-004 Execute and deadman state have no independent expiry

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md)

## 8.1 Fault identification

**P0** · Confirmed source behavior; deployment consequence requires verification. Scope is physical commissioning and isolated Linux/mock verification. Source [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp#L26), line 26. The impact is conditional on the configured command or visualization path. Occurrence frequency on a physical robot is unmeasured.

## 8.2 Fault symptoms

If the controlling UI or permit source disappears before its false update and other velocity traffic persists, bridge consent can remain stale. Physical effect depends on bridge flags, other gates and vendor state. This is a predicted symptom from static inspection.

## 8.3 Root cause

SetDeadman and SetExecuteRequested latch Bool values. AcceptCommand records local command receipt time. The watchdog ages that command receipt, not the two authorization states. The separate explorer permit timer cannot cover another writer to the general teleop topic.

```text
void
RosTeleopCore::SetDeadman(
    bool enabled
)
```

## 8.4 Failure mechanism

The above boundary sits between input reception and downstream response. Fault propagation and the responsible process are traced in the [command path review](../01_COMPLETE_PROJECT_FAULT_REPORT.md#follow-up-command-and-data-path-review).

## 8.5 Diagnostic procedure

On an isolated sourced Linux observer or approved stationary ROS terminal run:

```bash
ros2 topic info -v /booster_t2/teleop/execute_enable
```

Endpoint inspection should show the intended, documented writer or receiver. A graph snapshot alone cannot verify physical response. Confirm the observed issue in an offline/mock fixture before authorizing further work.

## 8.6 Step-by-step repair

1. Keep motion disabled and preserve the original logs, selected overlay and graph observations.
2. Keep the bridge execution-disabled on any unqualified graph. Compare deadman, execute and velocity writer ownership before motion commissioning.
3. Propose source-bound and expiring authorization independently of velocity receipt. Mock test loss of the consenting writer while unrelated valid velocity traffic continues. Require fresh authorization on restart or ownership transfer. This is a proposed change and test, not a deployed patch.

## 8.7 Alternative repair methods

Use a reduced passive profile to isolate the failing handoff. For diagnostics, ordinary RViz and a passive ROS CLI avoid the dashboard command-writer path. For implementation verification a mock or replay is reproducible offline.

## 8.8 Offline repair

No additional software dependency has been identified for this correction. Use the matching ARM64/Kilted staging overlay and the versioned source and fixtures. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Propose source-bound and expiring authorization independently of velocity receipt. Mock test loss of the consenting writer while unrelated valid velocity traffic continues. Require fresh authorization on restart or ownership transfer. Physical evidence remains a separate commissioning gate.

## 8.10 Rollback

Restore the prior staged overlay and original observation configuration. Keep physical execution disabled and restart only the owning passive process. Follow [recovery and rollback](../21_RECOVERY_AND_ROLLBACK_GUIDE.md) for any uncertain physical state.

## 8.11 Related faults

- [SAFE-001](SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md)
- [SAFE-002](SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md)
