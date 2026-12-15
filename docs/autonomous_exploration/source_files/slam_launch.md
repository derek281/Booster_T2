# SLAM input and odometry profile

[Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 21–45

Translate selected odometry and other launch configuration into child values.

```python
  21  def include_mapping(context, share):
  22      values = {name: LaunchConfiguration(name).perform(context) for name in (
  23          "rgb_topic", "depth_topic", "camera_info_topic", "odom_topic", "imu_topic",
  24          "frame_id", "odom_frame_id", "vo_frame_id", "odometry", "localization", "database_path",
  25          "use_sim_time", "approx_sync", "qos", "rviz", "initial_pose", "compact_depth",
  26          "planar_registration",
  27      )}
  28      mode = values.pop("odometry")
  29      values["visual_odometry"] = "true" if mode == "rgbd" else "false"
  30      if mode != "tf":
  31          values["odom_frame_id"] = ""
  32      if mode == "rgbd":
  33          # Never use the external /odom name as the internal VO output.
  34          values["odom_topic"] = "/rtabmap/visual_odom"
  35      configured_path = values["database_path"].strip()
  36      database = Path(configured_path).expanduser() if configured_path else default_database_path()
  37      if database.is_dir():
  38          raise RuntimeError(f"database_path must point to a database file, not a directory: {database}")
  39      if values["localization"] == "true":
  40          if not database.is_file() or database.stat().st_size == 0:
  41              raise RuntimeError(f"Localization requires an existing RTAB-Map database: {database}")
  42      else:
  43          database.parent.mkdir(parents=True, exist_ok=True)
  44      values["database_path"] = str(database)
  45      if LaunchConfiguration("gazebo_pose_prior").perform(context) == "true":
```

## Lines 68–93

Declare camera, odometry, database, synchronization and clock defaults.

```python
  68          DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
  69          DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
  70          DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
  71          DeclareLaunchArgument("odom_topic", default_value="/odom"),
  72          DeclareLaunchArgument("imu_topic", default_value="/rtabmap/unused_imu"),
  73          DeclareLaunchArgument("frame_id", default_value="base_footprint"),
  74          DeclareLaunchArgument("odom_frame_id", default_value="odom"),
  75          DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"),
  76          DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"],
  77                                description="External TF, external Odometry topic, or official RGB-D fallback"),
  78          DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]),
  79          DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"),
  80          DeclareLaunchArgument("database_path", default_value=str(default_db)),
  81          DeclareLaunchArgument(
  82              "compact_depth", default_value="true", choices=["true", "false"],
  83              description="Store depth in millimeters using RVL compression",
  84          ),
  85          DeclareLaunchArgument("use_sim_time", default_value="false"),
  86          DeclareLaunchArgument("gazebo_pose_prior", default_value="false", choices=["true", "false"]),
  87          DeclareLaunchArgument(
  88              "planar_registration", default_value="false", choices=["true", "false"],
  89              description="Constrain registration to x, y and yaw for a flat-floor base",
  90          ),
  91          DeclareLaunchArgument("approx_sync", default_value="true"),
  92          DeclareLaunchArgument("qos", default_value="2", choices=["0", "1", "2"]),
  93          DeclareLaunchArgument("rviz", default_value="false"),
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
