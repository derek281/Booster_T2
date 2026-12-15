# EXP-001 Forward depth gate cannot verify falls or blind spots

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Confirmed source behavior or verification gap |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py#L124) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | physical_frontier; configured depth input, /rtabmap/map, autonomy preview and optional teleop gate |
| Physical verification | Required |
| Probability | Present in current source. Field frequency is unmeasured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Route preview can appear clear with a hazard outside measured coverage. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Only the sampled central view and observed occupancy are evaluated; there is no commissioned drop-off or all-around hazard model.

Relevant current source near line 124:

```text
            return
        center = depth[msg.height // 4:msg.height * 3 // 4:4, msg.width // 4:msg.width * 3 // 4:4]
        valid = np.isfinite(center) & (center > 0)
```

## 8.4 Failure mechanism

Only the sampled central view and observed occupancy are evaluated; there is no commissioned drop-off or all-around hazard model. Likely downstream symptom: route preview can appear clear with a hazard outside measured coverage. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `rg -n 'center =|limit =|segment_clear' Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py`. Read the exact line and its enclosing branch. A source match identifies code intent only; compare the installed launch or running graph next.

Healthy evidence for this fault: Independent hazard coverage and manufacturer-approved physical conditions are established before any trial. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Keep actuation disabled and assess certified sensing and supervised containment. Exclude stairs, drop-offs and unverified terrain.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Treat this as a missing safety assurance boundary. No depth threshold patch proves floor or lateral clearance. A proposed design requires separately validated ground, footprint and side sensing, explicit camera pose, and a manufacturer-approved hazard response. Simulate misses and false clears before asking for a physical trial.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Independent hazard coverage and manufacturer-approved physical conditions are established before any trial. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [EXP-002 No reachable frontier or stale occupancy](EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md)
- [EXP-003 Stalled exploration stays halted](EXP-003_STALLED_EXPLORATION_STAYS_HALTED.md)
