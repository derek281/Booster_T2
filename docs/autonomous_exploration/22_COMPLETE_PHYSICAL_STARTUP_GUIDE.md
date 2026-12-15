# Complete Physical Startup Guide

## Passive startup and route preview

1. Use the approved maintenance connection and inspect the Jetson baseline. The first commands identify architecture and network interface addresses. Source the underlay and then the verified target overlay path.
2. Discover graph names before selecting inputs. If topic names differ from defaults, configure SLAM explicitly from observed producers.
3. Start SLAM by itself with a fresh database. This command observes the sensor graph and does not launch the motion bridge.
4. Start the frontier preview in another terminal sourced the same way. The explicit false flag prevents the hardware velocity publisher. The separate SLAM launch owns the map and TF.
5. Inspect outputs with the command reference. Shut down preview first, then allow RTAB-Map to close the database cleanly.

```bash
uname -m
ip -br address
source /opt/ros/kilted/setup.bash
source /path/to/verified/overlay/install/setup.bash
ros2 pkg prefix booster_t2_slam
ros2 node list
ros2 topic list -t
ros2 launch booster_t2_slam physical_robot.launch.py   use_sim_time:=false database_path:="$HOME/.ros/t2_passive_$(date +%s).db"
```

In the second sourced terminal this command observes that mapping instance and publishes only preview commands.

```bash
ros2 launch booster_t2_slam physical_exploration.launch.py   start_slam:=false hardware_motion:=false exploration_rviz:=true
```

Adjust only observed topic and frame names. The unverified hardware-drive profile is reserved for the separately approved acceptance phase.

[physical_robot.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py) · [physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py)

[Start here](00_START_HERE.md)
