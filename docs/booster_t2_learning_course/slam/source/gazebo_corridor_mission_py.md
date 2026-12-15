# Gazebo corridor mission source laboratory

This node drives a configured cart survey and hands a recorded map-frame destination to the navigation stack after inspecting the costmap.

[Open original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py).

| Lines | Trigger and result |
|---|---|
| 30–45 | The constructor declares survey arrays and validates complete XY pairs, station names and valid waypoint indices. It assembles an ordered queue of indexed waypoints. |
| 53–64 | Set up a stamped TF reader, publish the initial transient-local completion state, register the simulated truth and navigation grid callbacks, and schedule a 0.1-second timer. |
| 66–80 | Keep the matching simulated rig pose and latest costmap. Calculate age using the node's selected clock. |
| 82–88 | Request the latest map-to-base transform and reject missing or stale estimates. |
| 90–105 | Timer dispatch waits or commands zero velocity for stale truth, active station dwell, or a completed phase as appropriate. The initial route also waits for a map pose. |
| 107–134 | Compute truth-frame heading and distance to the current survey waypoint. On arrival pop the waypoint; at the designated index, record the independent map-frame pose. |
| 135–144 | Turn toward the final heading and publish a completed mapping flag before handing off the next phase. |
| 146–170 | Wait for active localization, a fresh clear costmap, and a subscriber before publishing one map-frame goal. The timer stops after publication or timeout. |

## Original source · lines 77–88

```python
    def age(self, stamp):
        """Return the age of a stamped input in simulation seconds."""
        stamp = Time.from_msg(stamp, clock_type=self.get_clock().clock_type)
        return (self.get_clock().now() - stamp).nanoseconds / 1e9

    def map_pose(self):
        """Read the independent RGB-D pose for recording a navigation target."""
        try:
            estimate = self.tf.lookup_transform("map", "base_footprint", Time())
        except TransformException:
            return None
        return estimate if 0.0 <= self.age(estimate.header.stamp) <= 1.0 else None
```

The clock-type argument places the reconstructed stamp into the same ROS clock domain as the node. At now=8.9 s and stamp=8.4 s, reported age is 0.5 s. If now is 7.9 s instead, the age is negative and the map estimate is rejected. During a backward simulation-clock jump, stale and future stamps are separate cases to investigate.

```mermaid
sequenceDiagram
    participant G as Simulated rig broadcaster
    participant M as Corridor mission
    participant C as Nav2 costmap
    participant N as Goal consumer
    G->>M: TFMessage with simulated truth pose
    C->>M: OccupancyGrid
    M->>M: Timer validates age and waypoint phase
    M->>M: Record map frame goal at designated waypoint
    M->>N: Publish goal after freshness and availability checks
```

The Nav2 stack consumes the goal, while the costmap topic producer supplies grid data. This is a cart-specific simulated mission. The virtual walking planner and the physical frontier route have their own startup paths and motion contracts.
