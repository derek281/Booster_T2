# RGB-D, RTAB-Map and TF

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 4. RGB-D, RTAB-Map and TF

### 4.1 Topic and executable trace

`slam.launch.py` resolves `rgb_topic`, `depth_topic` and `camera_info_topic`.
Its defaults are `/boostercamera/head/rgb`, `/boostercamera/head/depth` and
`/boostercamera/head/rgb/camera_info`. These are project defaults for two
`sensor_msgs/msg/Image` inputs and one `sensor_msgs/msg/CameraInfo`.
`simulation.launch.py:114–119` rewrites ROS-side bridge names when launch
arguments override the defaults. Real publishers are external to this
launcher and their names are hardware-unverified.

`rgbd_mapping.launch.py` resolves the upstream launch with
`get_package_share_directory("rtabmap_launch")`.
Inspection resolved both RTAB-Map package prefixes to `/opt/ros/kilted`.
The upstream file is `/opt/ros/kilted/share/rtabmap_launch/launch/rtabmap.launch.py`.
At line 286 it constructs the `rtabmap_slam/rtabmap` node with the mapping
subscription settings and remaps. The compiled ELF resides at
`/opt/ros/kilted/lib/rtabmap_slam/rtabmap`.
Local APT versions are **0.23.14** for the engine and **0.23.13** for the ROS
wrapper packages. The exact build versions appear in the installed
dependency table below.

The local checkout search did not find version-matched `CoreNode.cpp`,
`CoreWrapper.cpp/.h`, `CommonDataSubscriber*.cpp`, `MsgConversion.cpp`,
`MapsManager.cpp`, `Rtabmap.cpp` or `Memory.cpp`. The native callback,
publisher object and publish-statement line numbers therefore remain
unverified here. The installed ROS package metadata identifies
[rtabmap_ros](https://github.com/introlab/rtabmap_ros); the core engine is in
[RTAB-Map](https://github.com/introlab/rtabmap).
The installed launch source is reproduced and indexed in the atlas.

### 4.2 Mapping products

| Output | Producing path | Availability evidence |
|---|---|---|
| `/rtabmap/map` | Mapping process builds the occupancy grid from registered sensor observations and base poses; consuming planners subscribe to it | Project subscriptions and previous simulation evidence |
| `/rtabmap/cloud_map` | Mapping process aggregates RGB-D surface points into the map frame | RViz config, validator subscription and previous simulation evidence |
| `/rtabmap/mapData`, `/rtabmap/mapGraph` | RTAB-Map graph products and serialized mapping data | Validator subscriptions; publication source and on-demand rules unverified |
| `/rtabmap/mapPath`, `/rtabmap/info` | Graph trajectory and processing information | Previously observed graph or validator consumers; output at every frame not established |
| `/rtabmap/grid_prob_map`, `/rtabmap/cloud_ground`, `/rtabmap/cloud_obstacles` | Probability grid and segmented cloud products | Previously observed graph; installed native publish conditions and subscriber gating not established |
| `/rtabmap/visual_odom` | `rtabmap_odom/rgbd_odometry` under the project visual-odometry profile | Conditional launch wiring, not proof of a valid estimate |
| `/rtabmap/rgbd_image` | Configured `rtabmap_sync/rgbd_sync` relay when enabled | Upstream launch and walking profile |
| `/tf` | Dynamic chain published by mapping, configured odometry, joint-state and simulation components according to mode | Multiple separate TF edges; avoid conflicting publishers of one edge |
| `/tf_static` | Fixed robot description joints and static-transform nodes | Camera orientation and measured extrinsics must be correct |

### 4.3 Transform chain and timestamps

Cart model feedback gives `gazebo_cart_odom → base_footprint`; the articulated URDF gives base to trunk, head yaw, head pitch, and optical frames. The walking rig uses `t2_gazebo_odom` and derives head pose from model link transforms before applying the optical mount. RTAB-Map supplies `map → odometry frame` under the selected profile. For physical hardware, use the actual measured TF and a single time domain. RGB supplies appearance and feature information, depth supplies ray geometry, camera intrinsics map pixels into rays, and the sensor-time TF places those observations into the local and global map. Missing TF or incompatible timing invalidates that connection even when topic names are visible.

