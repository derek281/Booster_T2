# Physical startup as an inspection exercise

Connecting Ethernet makes a link available. Robot firmware, existing producers, project processes, and authorization each have separate startup conditions.

1. Inspect the host architecture and addresses. The first command shows machine architecture and the second displays interface addresses.
2. Source the installed Kilted underlay and the verified deployment overlay from the current terminal. Inspect the overlay prefix before interpreting the ROS graph.
3. List nodes and typed topics, then identify one publisher per expected physical input. Measure RGB/depth timing and check camera calibration and TF. Existing BoosterOS/firmware services depend on the deployed image.
4. Inspect the dashboard backend mode and configured subscriptions. Read the SLAM launch arguments, choose a fresh offline database or an intentional localization database, and verify the supplied odometry source before relying on the map.
5. Inspect perception model artifacts and image topics. Use offline media to understand output schemas. Retargeting preview and capture can be learned entirely without physical movement.
6. Review physical exploration and navigation configuration, permit timeout and command ownership as separate acceptance tasks. Localization, obstacle coverage, feedback and stability require physical evidence before relying on navigation.

```bash
uname -m
ip -br addr
source /opt/ros/kilted/setup.bash
ros2 pkg prefix booster_t2_slam
ros2 node list
ros2 topic list -t
ros2 launch booster_t2_slam physical_exploration.launch.py --show-args
```

The prefix may fail before sourcing the correct installed overlay. The launch query inspects arguments without starting the graph. Use real endpoint names from discovery, since defaults in source are hypotheses about the deployed system.
```mermaid
flowchart LR
  N0["Ethernet and host architecture"]
  N1["ROS and SDK discovery"]
  N2["Read-only sensor evidence"]
  N3["Mapping and perception"]
  N4["Preview and acceptance gates"]
  N0 --> N1 --> N2 --> N3 --> N4
```

[physical_t2_onboard.md](../../Booster_T2/docs/physical_t2_onboard.md) · [physical_t2_offline.md](../../Booster_T2/docs/physical_t2_offline.md)
