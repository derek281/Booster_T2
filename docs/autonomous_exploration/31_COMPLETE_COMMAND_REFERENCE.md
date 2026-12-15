# Complete Command Reference

All examples below are inspection or preview commands. Use the same ROS domain as the observed graph.

| Command | Meaning |
|---|---|
| uname -m / dpkg --print-architecture | Verify machine and package architecture. |
| ip -br address / printenv ROS_DOMAIN_ID RMW_IMPLEMENTATION | Inspect local network and ROS settings. |
| ros2 pkg prefix booster_t2_slam | Confirm the installed overlay which provides the package. |
| ros2 pkg executables booster_t2_slam | Verify console wrappers are present. |
| ros2 node list / ros2 node info /physical_frontier | Inspect discovered nodes and endpoints. |
| ros2 topic list -t / ros2 topic info /rtabmap/map -v | Verify input type, publishers and QoS. |
| ros2 topic echo /rtabmap/map --once --field info --qos-durability transient_local | Inspect retained grid metadata. |
| ros2 topic hz /boostercamera/head/depth | Measure actual received sample rate if that endpoint exists. |
| ros2 run tf2_ros tf2_echo map base_footprint | Inspect pose availability and frame names. |
| ros2 action list -t / ros2 lifecycle get /planner_server | Inspect separate Nav2 planner readiness. |
| ros2 topic echo /rgbd_navigation/path --once --qos-durability transient_local | Inspect a Nav2 preview result. |
| ros2 topic echo /booster_t2/autonomy/status --once --qos-durability transient_local | Read current frontier reason or state. |
| ros2 topic echo /booster_t2/autonomy/path --once --qos-durability transient_local | Read the retained frontier route. |
| ros2 topic echo /booster_t2/autonomy/observed_area_m2 --once --qos-durability transient_local | Read observed area. |
| ros2 topic echo /booster_t2/autonomy/preview_cmd_vel --once | Read desired preview velocities. |
| ros2 topic info /booster_t2/teleop/cmd_vel -v | Inspect publishers without issuing motion. |
| ros2 service list -t | Discover available start/cancel service types. |

The following service tests are for an isolated **hardware_motion=false** preview. Cancel validates route clear and zero preview; Start re-enables planning. Commands using ros2 launch --show-args below only print arguments.

```bash
ros2 launch booster_t2_slam physical_exploration.launch.py --show-args
ros2 launch booster_t2_slam rgbd_navigation.launch.py --show-args
ros2 service call /booster_t2/autonomy/cancel std_srvs/srv/Trigger "{}"
ros2 service call /booster_t2/autonomy/start std_srvs/srv/Trigger "{}"
```

Use the startup guide for database selection and clean shutdown. Physical drive activation is outside the verified command set.



[Start here](00_START_HERE.md)
