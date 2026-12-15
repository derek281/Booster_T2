# RET-002 Simulated axes or limits diverge from hardware

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/whole_body.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/whole_body.py#L22) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Plausible simulation does not match a physical body or joint layout. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Recorded or retargeted trajectories lack a commissioned target joint crosswalk and manufacturer motion authorization.

Relevant current source near line 22:

```text
    return LowerBodyMotion(
        legs.joint_names + upper.joint_names,
        np.concatenate((legs.qpos_indices, upper.qpos_indices)),
```

## 8.4 Failure mechanism

Recorded or retargeted trajectories lack a commissioned target joint crosswalk and manufacturer motion authorization. Likely downstream symptom: plausible simulation does not match a physical body or joint layout. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 topic info -v /booster_t2/retarget/joint_states`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
2. Run `rg -n 'retarget_whole_body' Booster_T2/ros2_ws/src/booster_t2_retarget`. Read the exact line and its enclosing branch. A source match identifies code intent only; compare the installed launch or running graph next.

Healthy evidence for this fault: Preview has no actuator subscriber; independent compatibility and supervised validation remain documented. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Keep preview isolated. Verify robot revision, joint direction, units and limits through read-only evidence, and use the manufacturer's supported motion interface.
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

Preview has no actuator subscriber; independent compatibility and supervised validation remain documented. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [RET-001 BVH input or MuJoCo asset is missing](RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md)
