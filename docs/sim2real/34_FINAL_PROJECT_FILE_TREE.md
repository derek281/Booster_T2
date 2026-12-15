# Project tree and proposed files

The repository-wide actual file and artifact tree is the final chapter of the [complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md). The following source/metadata subset was checked in the current workspace:

```text
Booster_T2/
├── tools/
│   ├── run_t2_walk.sh
│   ├── run_t2_walk.py
│   └── run_t2_gazebo_walk.py
└── ros2_ws/src/
    ├── booster_t2_bringup/launch/full_system.launch.py
    ├── booster_t2_sim2real/
    │   ├── booster_t2_sim2real/
    │   │   ├── __init__.py
    │   │   ├── capture.py
    │   │   ├── motion_file.py
    │   │   └── stationary_scan.py
    │   ├── launch/ [no source launch file]
    │   ├── resource/booster_t2_sim2real
    │   ├── package.xml
    │   ├── setup.cfg
    │   └── setup.py
    ├── booster_t2_ros_bridge/
    ├── booster_t2_retarget/
    ├── booster_t2_slam/
    ├── booster_t2_native_adapter/
    └── booster_t2_perception/
```

Proposed but unapplied paths are mock_audit.py, mock_audit.yaml, mock_audit.launch.py and the mock unit test under booster_t2_sim2real. The optional C++ example belongs in a standalone tutorial package. The only proposed edits to existing production files are package metadata/entry-point changes for the offline mock.
