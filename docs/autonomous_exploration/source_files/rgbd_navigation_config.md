# NavFn static preview costmap

[Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml](../../../Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 1–14

Planner selection and costmap frame.

```yaml
   1  planner_server:
   2    ros__parameters:
   3      planner_plugins: ["GridBased"]
   4      costmap_update_timeout: 5.0
   5      GridBased:
   6        plugin: "nav2_navfn_planner::NavfnPlanner"
   7        tolerance: 0.0
   8        use_astar: true
   9        allow_unknown: false
  10  
  11  global_costmap:
  12    global_costmap:
  13      ros__parameters:
  14        global_frame: map
```

## Lines 15–27

Static layer and inflation settings.

```yaml
  15        robot_base_frame: base_footprint
  16        track_unknown_space: true
  17        robot_radius: 0.25
  18        update_frequency: 2.0
  19        publish_frequency: 1.0
  20        always_send_full_costmap: true
  21        plugins: ["static_layer", "inflation_layer"]
  22        static_layer:
  23          plugin: "nav2_costmap_2d::StaticLayer"
  24          map_topic: /rtabmap/map
  25          map_subscribe_transient_local: true
  26        inflation_layer:
  27          plugin: "nav2_costmap_2d::InflationLayer"
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
