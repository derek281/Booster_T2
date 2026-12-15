# Safety And Command Authorization

The preview launch defaults hardware_motion=false. The current state machine is implicit. It starts enabled for planning, can pause on map/TF failures, can issue preview paths, can suppress drive for permit/depth/ownership loss, can latch a stall, and can be disabled by cancel. A false permit clears the stall condition. The permit application publishes three Bool streams every 100 ms while held. Release, leave, focus loss, Escape and shutdown publish false. Loss of freshness is also checked in the node. There is no explicit terminal completed state.
```mermaid
flowchart LR
  S0["Enabled preview"]
  S1["Fresh map and TF"]
  S2["Route or no reachable frontier"]
  S3["Optional authorization checks"]
  S4["Command, inhibit or cancel"]
  S0 --> S1 --> S2 --> S3 --> S4
```
Use a physical stop procedure independent of browser focus and network health. The C++ bridge watchdog is separate from the Python timer; hardware network-loss or firmware failure stop behavior remains an acceptance item. A boolean permit is not an authenticated owner or session lease. For a future physical system, latch disarmed on critical faults and require explicit fresh reauthorization after recovery instead of relying on graph rediscovery.

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [autonomy_permit.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py) · [booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp)

[Start here](00_START_HERE.md)
