# SAFE-002 SDK communication loss prevents confirming software stop

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp#L328) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | booster_t2_teleop_node; command, stop and watchdog path |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Software reports a stop or goes stale with no confirmed robot response. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Bridge watchdog and stop request depend on a working program and transport. Loss of either is a separate manufacturer stop scenario.

Relevant current source near line 328:

```text
        /*
         * STOP must actually execute when physical operation is armed.
         * The wrapper itself still requires execution_enabled_.
```

## 8.4 Failure mechanism

Bridge watchdog and stop request depend on a working program and transport. Loss of either is a separate manufacturer stop scenario. Likely downstream symptom: software reports a stop or goes stale with no confirmed robot response. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `rg -n 'watchdog|physical STOP' Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp`. Read the exact line and its enclosing branch. A source match identifies code intent only; compare the installed launch or running graph next.
2. Run `ros2 topic info -v /booster_t2/teleop/cmd_vel`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.

Healthy evidence for this fault: Mock watchdog path passes and vendor-supported loss behavior is independently validated before motion. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Use the manufacturer-approved stop procedure under qualified supervision. Restore communication only with passive observation and independent stop readiness.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Start with the configuration, dependency or commissioning correction above. A source patch needs evidence from the recorded failing case; the current diagnostic alone does not justify a speculative code change.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Mock watchdog path passes and vendor-supported loss behavior is independently validated before motion. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [SAFE-001 Publisher count is not global command arbitration](SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md)
- [SAFE-003 Restart or reconnect retains unexpected motion authority](SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md)
