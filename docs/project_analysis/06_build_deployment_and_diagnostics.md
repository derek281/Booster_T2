# Build, deployment and diagnostics

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 6. Build, deployment and diagnostics

### 6.1 Build provenance

CMake builds the native wrapper, probes, and libraries. ROS ament CMake
packages generate interfaces or C++ nodes, while ament Python packages
install module entry points and launch/configuration resources into the
overlay. Build, install, log and local binary directories are included in
the tree. Inside the workstation overlay, source the ROS underlay before the
Gazebo and project overlays. If a file exists both under `src` and an
installed package, the sourced package prefix determines which copy launches.
Use the [ARM64 installation](../../Booster_T2/docs/physical_t2_onboard.md) and
[offline bundle](../../Booster_T2/docs/physical_t2_offline.md) guides for cached debs,
architecture-compatible wheels and SDK libraries. Gazebo and dashboard aren't
required for the minimal onboard observation graph unless selected by the
deployment profile.

### 6.2 Read-only diagnostics

Resolve binaries and identify the installed engine/wrapper split:

```bash
ros2 pkg prefix rtabmap_launch
ros2 pkg prefix rtabmap_slam
ros2 pkg executables booster_t2_slam
dpkg-query -W 'ros-kilted-rtabmap*'
ldd "$(ros2 pkg prefix rtabmap_slam)/lib/rtabmap_slam/rtabmap"
ros2 launch booster_t2_bringup full_system.launch.py --show-args
```

After sourcing the matching ROS graph, inspect observers, endpoints,
types, rates, callback APIs and the fixed-frame chain:

```bash
ros2 node list
ros2 node info /rtabmap/rtabmap
ros2 topic list -t
ros2 topic info --verbose /boostercamera/head/rgb
ros2 topic hz /boostercamera/head/depth
ros2 topic info --verbose /rtabmap/cloud_map
ros2 service list -t
ros2 action list -t
ros2 param list /rtabmap/rtabmap
ros2 run tf2_ros tf2_echo map base_footprint
ip -brief address
ip route
```

For a saved mapping result, verify the database pathname and size with
`stat /path/to/map.db`, and inspect tables with
`sqlite3 -readonly /path/to/map.db '.tables'` if SQLite is already installed.
An RViz `map` error requires checking that RTAB-Map started, opened a file
for its database, received synchronized frames and published the map edge.
The project's latest default-path fix lives in `slam.launch.py:16–42`.

#### Installed local RTAB-Map package versions

| Package | Installed version |
| --- | --- |
| ros-kilted-rtabmap | 0.23.14-1noble.20261128.000453 |
| ros-kilted-rtabmap-conversions | 0.23.13-1noble.20261128.011158 |
| ros-kilted-rtabmap-launch | 0.23.13-1noble.20261129.004441 |
| ros-kilted-rtabmap-msgs | 0.23.13-1noble.20261125.115652 |
| ros-kilted-rtabmap-odom | 0.23.13-1noble.20261128.023208 |
| ros-kilted-rtabmap-rviz-plugins | 0.23.13-1noble.20261129.003315 |
| ros-kilted-rtabmap-slam | 0.23.13-1noble.20261128.023213 |
| ros-kilted-rtabmap-sync | 0.23.13-1noble.20261128.012638 |
| ros-kilted-rtabmap-util | 0.23.13-1noble.20261128.020217 |
| ros-kilted-rtabmap-viz | 0.23.13-1noble.20261128.020215 |


