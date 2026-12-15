# Launch and configuration changes

Reuse the existing `full_system.launch.py` modes. SIM and physical observations must join isolated graphs. For the first stationary commissioning start with passive CLI/RViz. Verify source topics and base/head TF before enabling mapping, then start SHADOW with the approved target configuration. Integrated REAL currently remains observation-only.

| Profile | Existing selection | Acceptance requirement |
| --- | --- | --- |
| Isolated simulation | SIM, optional cart or external virtual T2 | Only simulated producers and ROS domain defined for development |
| Stationary observation | SHADOW, SLAM disabled until camera ready | No command owner or vendor motion bridge armed |
| Stationary mapping | physical_robot.launch.py with verified camera and odometry values | Explicit db file, timestamp/TF readiness, one mapper |
| Physical route preview | physical_exploration.launch.py default motion disabled | No SDK velocity writer and bounded status/route freshness |
| Dashboard observer | Proposed A/B patches in staging | Validate no command publisher or action client and no arming side effect |

Config values to carry: device revision, frame names, color/depth/calibration endpoints, source encoding, sensor-specific QoS, odometry selection, map database location, target ROS domain and native network profile. The plan does not require a duplicate physical bringup package. Use the [optional mock launch/config](../sim2real/21_LAUNCH_AND_CONFIGURATION_GUIDE.md) if implementing the classroom fixture.
