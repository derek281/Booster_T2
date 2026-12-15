# SAFE-003 Restart or reconnect retains unexpected motion authority

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py#L21) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | autonomy_permit, physical_frontier and bridge; permit and execute/deadman inputs |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Reboot changes which node or permit controls motion. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Boot units, dashboard flags, held permit and firmware modes are separate state machines.

Relevant current source near line 21:

```text

        def publish(value):
            for publisher in publishers:
```

## 8.4 Failure mechanism

Boot units, dashboard flags, held permit and firmware modes are separate state machines. Likely downstream symptom: reboot changes which node or permit controls motion. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `systemctl --user list-unit-files`.
2. Run `ros2 topic info -v /booster_t2/autonomy/permit`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.

Healthy evidence for this fault: No motion is armed automatically after startup or reconnect. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Rehearse restart offline; verify default-off execution and require new operator authorization after recovery.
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

No motion is armed automatically after startup or reconnect. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [SAFE-001 Publisher count is not global command arbitration](SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md)
- [SAFE-002 SDK communication loss prevents confirming software stop](SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md)
