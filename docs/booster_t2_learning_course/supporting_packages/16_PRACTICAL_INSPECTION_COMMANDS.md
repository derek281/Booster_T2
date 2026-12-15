# Interfaces, bringup and SDK bridge · Practical Inspection Commands

The first command locates symbols and endpoint registration without running the component. In an existing ROS session, the second and third commands inspect discovered nodes and streams.

```bash
rg -n "create_subscription|create_publisher|def |executable" Booster_T2/ros2_ws/src/booster_t2_bringup/launch
ros2 node list
ros2 topic list -t
```

[19_PRACTICAL_DEBUGGING_METHODS.md](../19_PRACTICAL_DEBUGGING_METHODS.md)

[Course index](../00_START_HERE.md)
