# PER-003 Model starts but detections remain empty or mislabeled

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P2 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py#L18) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Valid frames arrive and outputs stay empty or unexpected. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Model class set, thresholds, resizing and scene can mask detections.

Relevant current source near line 18:

```text

    def __init__(
        self,
```

## 8.4 Failure mechanism

Model class set, thresholds, resizing and scene can mask detections. Likely downstream symptom: valid frames arrive and outputs stay empty or unexpected. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 node list`. Compare discovered process identities with the selected profile. If a producer is absent, check startup logs and package prefixes.
2. Run `ros2 param list /yolo_node`.
3. Run `stat /path/to/approved/model`. Verify that the file or directory exists, has the intended metadata and is the correct file type. If absent follow the asset or overlay evidence.

Healthy evidence for this fault: Known inputs give expected labels and no false readiness assumption is made. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Run an offline positive and negative fixture and inspect model class map and configuration.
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

Known inputs give expected labels and no false readiness assumption is made. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [PER-001 CUDA inference backend incompatible with JetPack](PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md)
- [PER-002 YOLO or OCR wired to wrong RGB source](PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md)
