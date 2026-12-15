# SLAM-003 Blank database path made RViz global frame unavailable

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Observed historical fault with source fix present |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py#L35) |
| Scope | WinDevPC WSL2 / isolated offline development graph. |
| Interfaces and nodes | /rtabmap/rtabmap, slam_rviz; map TF and /rtabmap/cloud_map |
| Physical verification | Local reproduction or static review |
| Probability | Observed on an older setup. Current source has the fix; stale installed overlays remain exposed. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Observed SQLite fatal error using the repository directory and blank RViz. Saved workstation log ~/.ros/log/rtabmap_1383526_1797242258323.log, line 38. Later test evidence in the conversation showed the corrected launch created a database and emitted a cloud.

## 8.3 Root cause

Older integrated launch forwarded an empty database path. Current source makes a timestamped path and rejects a directory.

Relevant current source near line 35:

```text
        values["odom_topic"] = "/rtabmap/visual_odom"
    configured_path = values["database_path"].strip()
    database = Path(configured_path).expanduser() if configured_path else default_database_path()
```

## 8.4 Failure mechanism

Older integrated launch forwarded an empty database path. Current source makes a timestamped path and rejects a directory. Likely downstream symptom: observed SQLite fatal error using the repository directory and blank RViz. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

WinDevPC WSL2 / isolated offline development graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 pkg prefix booster_t2_slam`. Confirm the returned path is the approved workspace install or system underlay. Resolve duplicate/stale prefixes before restarting.
2. Run `stat /path/to/map.db`. Verify that the file or directory exists, has the intended metadata and is the correct file type. If absent follow the asset or overlay evidence.
3. Run `rg -n 'configured_path|default_database_path' Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py`. Read the exact line and its enclosing branch. A source match identifies code intent only; compare the installed launch or running graph next.

Healthy evidence for this fault: RTAB-Map opens a database file and supplies map TF and a nonempty cloud. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Source the rebuilt overlay or specify a fresh writable database filename. Preserve the existing maps.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

The checkout already contains the repair in `include_mapping`. An older overlay can be corrected by rebuilding the source in a separate install and sourcing that prefix. The compatibility workaround is an explicit, writable `database_path:=/absolute/path/new-map.db`. Rebuild `booster_t2_slam` only in the approved scratch overlay and reproduce with a local SIM camera fixture.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a fresh local SIM profile or a saved fixture to isolate the regression. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

RTAB-Map opens a database file and supplies map TF and a nonempty cloud. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [SLAM-001 RTAB-Map has no synchronized RGB-D frames](SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md)
- [SLAM-002 Wrong camera calibration or depth alignment](SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md)
- [SLAM-004 Odometry profile mismatches available inputs](SLAM-004_ODOMETRY_PROFILE_MISMATCHES_AVAILABLE_INPUTS.md)
