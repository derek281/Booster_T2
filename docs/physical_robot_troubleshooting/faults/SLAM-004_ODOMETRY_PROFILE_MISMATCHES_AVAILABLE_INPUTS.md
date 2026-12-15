# SLAM-004 Odometry profile mismatches available inputs

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py#L28) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | /rtabmap/rtabmap; /odom, /rtabmap/visual_odom, TF |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Missing map chain or unusable visual odometry. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

TF, Odometry message and RGB-D VO profiles use different inputs. Shared project launch sets ICP disabled.

Relevant current source near line 28:

```text
    )}
    mode = values.pop("odometry")
    values["visual_odometry"] = "true" if mode == "rgbd" else "false"
```

## 8.4 Failure mechanism

TF, Odometry message and RGB-D VO profiles use different inputs. Shared project launch sets ICP disabled. Likely downstream symptom: missing map chain or unusable visual odometry. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 topic info -v /odom`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
2. Run `ros2 topic info -v /rtabmap/visual_odom`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
3. Run `ros2 param get /rtabmap/rtabmap odom_frame_id`. Confirm the effective runtime value matches the selected mode. A missing parameter may mean the wrong node or overlay.

Healthy evidence for this fault: Configured source supplies plausible poses at observation time. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Select only a verified input branch. Inspect timestamp, message frame and single TF authority; use playback to qualify VO separately.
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

Configured source supplies plausible poses at observation time. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [SLAM-001 RTAB-Map has no synchronized RGB-D frames](SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md)
- [SLAM-002 Wrong camera calibration or depth alignment](SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md)
- [SLAM-003 Blank database path made RViz global frame unavailable](SLAM-003_BLANK_DATABASE_PATH_MADE_RVIZ_GLOBAL_FRAME_UNAVAILABLE.md)
