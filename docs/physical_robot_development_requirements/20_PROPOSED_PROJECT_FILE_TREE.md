# Proposed project file tree

The [existing full source atlas](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) contains the broader tree. The plan adds no production package. Proposed narrow changes stay in existing modules:

```text
Booster_T2/
├── dashboard/
│   ├── scripts/start_dashboard.sh                      [review diff A]
│   └── backend/app/robots/booster_t2/ros/ros_manager.py [review diff B]
└── ros2_ws/src/
    ├── booster_t2_slam/
    │   └── booster_t2_slam/physical_frontier.py         [review diff C]
    └── booster_t2_sim2real/
        └── booster_t2_sim2real/capture.py                [review diff D]
```

Use existing robot bringup, SLAM and retarget executables. No replacement controller is proposed. If hardware discovery exposes a true conversion gap, first write the measured input contract and identify the smallest responsible module. The optional mock files are already described in the [Sim-to-Real manual](../sim2real/34_FINAL_PROJECT_FILE_TREE.md). The [diff appendix](23_PROPOSED_CODE_AND_PATCHES.md) is intentionally unapplied.
