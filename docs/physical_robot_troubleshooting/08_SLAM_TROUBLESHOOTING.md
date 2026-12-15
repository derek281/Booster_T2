# SLAM troubleshooting

Trace RGB, aligned depth and CameraInfo simultaneously through the mapper, then confirm timestamped odometry and optical TF. Check the database path before tuning queues. Inspect map and cloud separately from RViz.

## Fault guides

- [SLAM-001 RTAB-Map has no synchronized RGB-D frames](faults/SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md) (P1)
- [SLAM-002 Wrong camera calibration or depth alignment](faults/SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md) (P1)
- [SLAM-003 Blank database path made RViz global frame unavailable](faults/SLAM-003_BLANK_DATABASE_PATH_MADE_RVIZ_GLOBAL_FRAME_UNAVAILABLE.md) (P1)
- [SLAM-004 Odometry profile mismatches available inputs](faults/SLAM-004_ODOMETRY_PROFILE_MISMATCHES_AVAILABLE_INPUTS.md) (P1)
- [SLAM-005 RViz fixed frame or cloud QoS does not match](faults/SLAM-005_RVIZ_FIXED_FRAME_OR_CLOUD_QOS_DOES_NOT_MATCH.md) (P2)
- [SLAM-006 Localization database absent or incompatible](faults/SLAM-006_LOCALIZATION_DATABASE_ABSENT_OR_INCOMPATIBLE.md) (P1)
- [TF-001 Head extrinsics or TF authority are incorrect](faults/TF-001_HEAD_EXTRINSICS_OR_TF_AUTHORITY_ARE_INCORRECT.md) (P0)
- [TF-002 Physical sensors use mixed simulated or wall clock](faults/TF-002_PHYSICAL_SENSORS_USE_MIXED_SIMULATED_OR_WALL_CLOCK.md) (P0)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Signal path and expected contracts

| Interface | Role | What to inspect |
| --- | --- | --- |
| /boostercamera/head/rgb | Default raw Image input | Camera publisher, recent header, encoding and native topic remap |
| /boostercamera/head/depth | Default aligned Image input | Alignment, mm for 16UC1 or m for 32FC1 where verified, valid range and source time |
| /boostercamera/head/rgb/camera_info | Calibration for matching profile | Dimensions, focal lengths and optical frame |
| /odom or selected odometry TF | Base pose source | Configured branch in slam.launch.py, single frame authority and availability at sensor time |
| /rtabmap/visual_odom | RGB-D VO profile output | Exists only when relevant odometry launch branch is available |
| /rtabmap/map | OccupancyGrid for planner | Actual nonempty messages, frame and freshness |
| /rtabmap/cloud_map | PointCloud2 for visualization | Data and transform availability under the selected RViz configuration |
| /rtabmap/mapData, /rtabmap/mapGraph, /rtabmap/info | Graph/map diagnostics | Verify actual publication conditions for the installed version |

Start with `/booster/common/diagnostics` if the integrated monitor is enabled. If messages reach all three camera subscribers, inspect header timestamps and calibrated TF before increasing queues. For walking or severe drift, replay a controlled signed transform/odom fixture with the intended launch arguments. Compare the correct launch's TF and declared RGB synchronization config. Fix mapping output first before tuning frontier parameters.
