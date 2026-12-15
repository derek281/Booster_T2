# Operating cases

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 3. Operating cases

| Case | Selection | Code-level result | Failure or verification boundary |
|---|---|---|---|
| A. Simulation | Integrated `mode:=SIM` or dedicated walking runner | Gazebo renders camera inputs; TF/clock graph supplies sim time; RTAB-Map and optional RViz consume it | Cart and walking T2 are different runtime entry points |
| B. Physical | `physical_robot.launch.py`, or SHADOW/REAL integration | Maps from configured ROS inputs with wall-clock stamps; physical SDK path is separate | Verify actual camera feeds and coordinate frames before motion |
| C. Disconnected physical | Physical launch without external feeds | Input diagnostics wait; RTAB-Map cannot synchronize frames | Use SIM or recorded input for visual testing |
| D. Mapping | `localization:=false` | Incremental RTAB-Map and writable database | Invalid/missing database parent or camera TF prevents operation |
| E. Localization | `localization:=true database_path:=…` | Requires an existing nonempty database; localization constrains operation to existing data | Existing database must be compatible with sensor frames |
| F. External TF | `odometry:=tf` | Uses configured `odom_frame_id` to find base at sensor time | Exactly one authority per dynamic TF edge |
| G. Odometry message | `odometry:=topic` | Clears configured TF odometry frame and remaps the odom subscriber | Correct `Odometry` timestamps and frame metadata required |
| H. RGB-D visual odometry | `odometry:=rgbd` | Enables the external `rgbd_odometry` executable and maps its output to `/rtabmap/visual_odom` | Visual scene quality and success of odometry remain runtime properties |
| I. Stereo odometry | Present in installed upstream launch | Upstream `stereo_odometry` action and left/right input remaps are indexed below | No stereo profile in the shared project wrapper |
| J. ICP odometry | Present in installed upstream launch | Upstream `icp_odometry` executable supports scan-based configuration | Shared wrapper sets `icp_odometry=false`; no evidence of cart ICP output |
| K. Compressed transport | Upstream compressed and relay paths | Upstream image transport can republish into expected inputs | Project RGB-D wrapper explicitly passes `compressed=false` |
| L. Raw transport | Current shared wrapper | Raw image and calibration topics are passed to the upstream launch | Payload encoding, aligned depth and timing still matter |
| M. RGB-D sync | Shared `slam.launch.py` disables separate relay; walking may enable `rgbd_sync` | Synchronization takes place with separate inputs in the mapping node or in a dedicated `rtabmap_sync/rgbd_sync` publisher, respectively | `approx_sync` for raw inputs and `approx_rgbd_sync` affect different stages |

