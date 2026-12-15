# TF-001 Head extrinsics or TF authority are incorrect

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf](../../../Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf#L29) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Walls tilt or smear as the head changes orientation. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Simulator joints and optical geometry are not calibrated physical transforms. Duplicate broadcasters can disagree.

Relevant current source near line 29:

```text
  <link name="head_booster_stereo_rgb_link"/>
  <joint name="head_booster_stereo_rgb_joint" type="fixed">
    <parent link="head_pitch_link"/>
```

## 8.4 Failure mechanism

Simulator joints and optical geometry are not calibrated physical transforms. Duplicate broadcasters can disagree. Likely downstream symptom: walls tilt or smear as the head changes orientation. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 topic info -v /tf`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
2. Run `ros2 topic info -v /tf_static`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
3. Run `timeout 8s ros2 run tf2_ros tf2_echo BASE_FRAME CAMERA_FRAME`. Look for a continuous transform with plausible values. An unknown frame or extrapolation asks for TF-authority and time review.

Healthy evidence for this fault: Fixed geometry aligns with calibrated frames and no competing edge feeds exist. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Use measured hardware extrinsics with one authority per edge. Verify axes and translation in stationary observations.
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

Fixed geometry aligns with calibrated frames and no competing edge feeds exist. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [TF-002 Physical sensors use mixed simulated or wall clock](TF-002_PHYSICAL_SENSORS_USE_MIXED_SIMULATED_OR_WALL_CLOCK.md)
