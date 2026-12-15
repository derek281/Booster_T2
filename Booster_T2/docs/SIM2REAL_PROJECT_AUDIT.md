# Sim2Real project audit

The checkout is `booster_t2_merged`, branch `dev2`. Its starting commit was
`ace1dbf`, followed in history by `38b1b8c` and `3383ade`. Existing
uncommitted dashboard, walking, stair, cart and physical-exploration work was
present and retained. The implementation stays in `Booster_T2/ros2_ws`.

| Source | Reusable function |
| --- | --- |
| `ros2_ws/src/booster_t2_slam` | Gazebo articulated cart, RGB-D bridges, RTAB-Map, hardware mapping, frontier preview and SDK velocity gate |
| `ros2_ws/src/booster_t2_ros_bridge` | C++ high-level SDK commands, physical execution gate and teleop watchdog |
| `ros2_ws/src/booster_ros2_interface`, `booster_sdk_msgs` | Project and SDK ROS message definitions |
| `ros2_ws/src/booster_t2_retarget` | BVH and human-pose simulation feedback |
| `ros2_ws/src/booster_t2_perception` | YOLO and PaddleOCR launch and implementation |
| `tools/run_t2_gazebo_walk.py`, `tools/run_t2_walk.py` | Virtual T2 walking using the existing MuJoCo controller |
| `assets/booster_assets/robots/T2` | T2 URDF variants and model assets |
| `sdk/booster_robotics_sdk`, `cmake/BoosterSdkLibrary.cmake` | Bundled SDK source boundary and native library discovery |
| `tools/booster_real_readonly_probe.cpp` | Native typed DDS inspection with no motion |
| `dashboard` | Simulation streaming and separate physical camera/RViz views |

The inspected environment provides ROS 2 Kilted and a local extracted
Gazebo runtime under `ros2_ws/.gazebo-runtime`. Keep that build overlay
separate from the onboard ARM64 installation. No Docker layer is needed by
the new launch. Native camera names, DDS publication rates, joint order and
axis compatibility remain hardware-dependent. See [native interfaces](BOOSTER_T2_NATIVE_INTERFACES.md)
and [implementation progress](IMPLEMENTATION_PROGRESS.md).
