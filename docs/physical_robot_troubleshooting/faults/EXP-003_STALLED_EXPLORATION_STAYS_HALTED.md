# EXP-003 Stalled exploration stays halted

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P2 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py#L234) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | physical_frontier; permit, status, path and map-to-base TF |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Explorer reports stalled and commands stop. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Odometry failure, blockage or inability to walk can all defeat progress thresholds.

Relevant current source near line 234:

```text
            self.stalled = True
            self.stop("Motion stalled. Release the permit before retrying.")
            return
```

## 8.4 Failure mechanism

Odometry failure, blockage or inability to walk can all defeat progress thresholds. Likely downstream symptom: explorer reports stalled and commands stop. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `timeout 8s ros2 topic echo --once --qos-durability transient_local /booster_t2/autonomy/status`. Expect a fresh sample or status. If nothing arrives, check the endpoint name, QoS and whether the owner is active.
2. Run `timeout 8s ros2 run tf2_ros tf2_echo map base_footprint`. Look for a continuous transform with plausible values. An unknown frame or extrapolation asks for TF-authority and time review.

Healthy evidence for this fault: Isolation test confirms stall status and required permit release without unsolicited restart. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Release permit, halt trial and diagnose pose versus physical obstacle. Recover via preview and explicit reauthorization only.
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

Isolation test confirms stall status and required permit release without unsolicited restart. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [EXP-001 Forward depth gate cannot verify falls or blind spots](EXP-001_FORWARD_DEPTH_GATE_CANNOT_VERIFY_FALLS_OR_BLIND_SPOTS.md)
- [EXP-002 No reachable frontier or stale occupancy](EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md)
