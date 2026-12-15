# INT-002 Integrated profile is missing its authoritative input provider

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py#L29) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Individual nodes run while mapping waits for camera, TF or state. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

The input monitor cannot create an original robot camera or TF driver. Optional features also have separate dependencies.

Relevant current source near line 29:

```text
    actions = [
        Node(package="booster_t2_native_adapter", executable="input_monitor", parameters=[clock, rgb_topics]),
        Node(package="booster_t2_sim2real", executable="capture", parameters=[clock, {
```

## 8.4 Failure mechanism

The input monitor cannot create an original robot camera or TF driver. Optional features also have separate dependencies. Likely downstream symptom: individual nodes run while mapping waits for camera, TF or state. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 node list`. Compare discovered process identities with the selected profile. If a producer is absent, check startup logs and package prefixes.
2. Run `ros2 topic info -v /tf`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
3. Run `ros2 pkg prefix booster_t2_perception`. Confirm the returned path is the approved workspace install or system underlay. Resolve duplicate/stale prefixes before restarting.

Healthy evidence for this fault: Every selected feature has a verified upstream publisher or dependency. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Build the passive provider graph first and enable one optional package at a time.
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

Every selected feature has a verified upstream publisher or dependency. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [INT-001 Integrated REAL is observation-only](INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md)
- [INT-003 Producer exits while panel stays online](INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md)
