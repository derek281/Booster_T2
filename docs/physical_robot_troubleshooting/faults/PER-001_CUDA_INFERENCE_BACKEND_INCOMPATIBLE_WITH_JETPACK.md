# PER-001 CUDA inference backend incompatible with JetPack

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_perception/config/yolo.yaml](../../../Booster_T2/ros2_ws/src/booster_t2_perception/config/yolo.yaml#L6) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Model fails to initialize though RGB is present. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Desktop CUDA wheel metadata does not establish compatibility with Jetson JetPack and target Python.

Relevant current source near line 6:

```text
    annotated_image_topic: /yolo/image
    device: cuda:0
    image_size: 640
```

## 8.4 Failure mechanism

Desktop CUDA wheel metadata does not establish compatibility with Jetson JetPack and target Python. Likely downstream symptom: model fails to initialize though RGB is present. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `uname -m`. Check the running target CPU machine string. A mismatch requires switching the artifact architecture.
2. Run `python3 -m pip show torch paddlepaddle paddlepaddle-gpu`.
3. Run `cat /etc/nv_tegra_release`.

Healthy evidence for this fault: Known fixture runs without backend errors and reports the selected device. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Stage the vendor-supported JetPack wheel set or validate a supported CPU profile. Keep inference optional for initial mapping.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Start with the configuration, dependency or commissioning correction above. A source patch needs evidence from the recorded failing case; the current diagnostic alone does not justify a speculative code change.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

Stage the approved hardware-compatible CPython 3.12/aarch64 wheels or vendor runtime and local assets. Check filenames, SHA-256 manifests, ABI tags and dependency closure in matching staging. Use `pip install --no-index --find-links /absolute/path/to/wheels -r /absolute/path/to/locked.txt` only in a new approved venv. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Known fixture runs without backend errors and reports the selected device. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [PER-002 YOLO or OCR wired to wrong RGB source](PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md)
- [PER-003 Model starts but detections remain empty or mislabeled](PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md)
