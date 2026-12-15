# RET-001 BVH input or MuJoCo asset is missing

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py#L37) |
| Scope | WinDevPC WSL2 / isolated offline development graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Local reproduction or static review |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Retarget launch exits or mesh/model cannot load. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

The node requires one clip or dataset and a consistent T2 model with its referenced assets.

Relevant current source near line 37:

```text
        if not model or bool(bvh) == bool(dataset):
            raise ValueError('Set model_path and exactly one of bvh_path or dataset_dir.')
        if self.mode not in RETARGETERS:
```

## 8.4 Failure mechanism

The node requires one clip or dataset and a consistent T2 model with its referenced assets. Likely downstream symptom: retarget launch exits or mesh/model cannot load. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

WinDevPC WSL2 / isolated offline development graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 launch booster_t2_retarget bvh_retarget.launch.py --show-args`.
2. Run `stat /path/to/model /path/to/clip`. Verify that the file or directory exists, has the intended metadata and is the correct file type. If absent follow the asset or overlay evidence.

Healthy evidence for this fault: Known clip previews and the joint sample names are stable. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Select one valid BVH input and the approved complete model tree.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Start with the configuration, dependency or commissioning correction above. A source patch needs evidence from the recorded failing case; the current diagnostic alone does not justify a speculative code change.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a fresh local SIM profile or a saved fixture to isolate the regression. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Known clip previews and the joint sample names are stable. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [RET-002 Simulated axes or limits diverge from hardware](RET-002_SIMULATED_AXES_OR_LIMITS_DIVERGE_FROM_HARDWARE.md)
