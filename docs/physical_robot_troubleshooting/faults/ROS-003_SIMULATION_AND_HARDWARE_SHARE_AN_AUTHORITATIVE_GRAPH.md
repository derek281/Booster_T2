# ROS-003 Simulation and hardware share an authoritative graph

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py#L41) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | /clock, /tf, /tf_static and /booster_t2/teleop/cmd_vel |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Duplicate clocks, frames or command writers cause inconsistent state. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Identical topic and frame names can coexist across accidentally mixed profiles. Cart reservation does not enforce robot-wide command ownership.

Relevant current source near line 41:

```text

def reserve_simulation(context, resources, rgb_topic):
    domain = int(context.environment.get("ROS_DOMAIN_ID") or "0")
```

## 8.4 Failure mechanism

Identical topic and frame names can coexist across accidentally mixed profiles. Cart reservation does not enforce robot-wide command ownership. Likely downstream symptom: duplicate clocks, frames or command writers cause inconsistent state. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 topic info -v /clock`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
2. Run `ros2 topic info -v /tf`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
3. Run `ros2 topic info -v /booster_t2/teleop/cmd_vel`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.

Healthy evidence for this fault: Physical passive graph has the intended clock, no simulated writer and one authority per frame edge. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Keep robot disarmed and separate ROS domains. Confirm authority for each frame edge and keep simulated command paths isolated.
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

Physical passive graph has the intended clock, no simulated writer and one authority per frame edge. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [ROS-001 Discovered message type is unavailable locally](ROS-001_DISCOVERED_MESSAGE_TYPE_IS_UNAVAILABLE_LOCALLY.md)
- [ROS-002 QoS incompatible for a discovered stream](ROS-002_QOS_INCOMPATIBLE_FOR_A_DISCOVERED_STREAM.md)
- [ROS-004 Joystick device or topic supplies no usable samples](ROS-004_JOYSTICK_DEVICE_OR_TOPIC_SUPPLIES_NO_USABLE_SAMPLES.md)
