# TF and robot description troubleshooting

For mapping trace map to odometry to base through the articulated head and optical camera frame. Validate frame names, units, clock epoch, transform authority and measured physical mounting geometry before walking.

## Fault guides

- [TF-001 Head extrinsics or TF authority are incorrect](faults/TF-001_HEAD_EXTRINSICS_OR_TF_AUTHORITY_ARE_INCORRECT.md) (P0)
- [TF-002 Physical sensors use mixed simulated or wall clock](faults/TF-002_PHYSICAL_SENSORS_USE_MIXED_SIMULATED_OR_WALL_CLOCK.md) (P0)
- [SLAM-001 RTAB-Map has no synchronized RGB-D frames](faults/SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md) (P1)
- [SLAM-002 Wrong camera calibration or depth alignment](faults/SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md) (P1)
- [SLAM-003 Blank database path made RViz global frame unavailable](faults/SLAM-003_BLANK_DATABASE_PATH_MADE_RVIZ_GLOBAL_FRAME_UNAVAILABLE.md) (P1)
- [SLAM-004 Odometry profile mismatches available inputs](faults/SLAM-004_ODOMETRY_PROFILE_MISMATCHES_AVAILABLE_INPUTS.md) (P1)
- [SLAM-005 RViz fixed frame or cloud QoS does not match](faults/SLAM-005_RVIZ_FIXED_FRAME_OR_CLOUD_QOS_DOES_NOT_MATCH.md) (P2)
- [SLAM-006 Localization database absent or incompatible](faults/SLAM-006_LOCALIZATION_DATABASE_ABSENT_OR_INCOMPATIBLE.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)
