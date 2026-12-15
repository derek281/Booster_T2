# Kinematics and TF

Forward kinematics computes link poses from joint coordinates. Inverse kinematics finds joint coordinates that meet a pose or direction target. TF stores time-indexed frame relationships. A camera mounted on a moving head needs the observation-time transform for reliable point placement.

## Worked example

Write Tᴬᴮ for a rigid transform taking B coordinates to A. Then pᴬ=Tᴬᴮpᴮ for a homogeneous point and Tᴬᶜ=TᴬᴮTᴮᶜ. Its inverse uses Rᵀ and −Rᵀt, where R is a rotation matrix and t is translation. A quaternion represents the rotation with four components under unit-length normalization and has an equivalent negated representation. A point 1 m along camera x, with camera rotated +90° around parent z and located at (2,3), lands at (2,4) in the parent plane.

For a moving head at 1 rad/s, a 0.1 s stamp error means roughly 0.1 rad heading error. A point 3 m away shifts about 0.3 m laterally for a small angle.

## Read the implementation

[slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · lines 73–84 in the inspected worktree.

```python
        DeclareLaunchArgument("frame_id", default_value="base_footprint"),
        DeclareLaunchArgument("odom_frame_id", default_value="odom"),
        DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"),
        DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"],
                              description="External TF, external Odometry topic, or official RGB-D fallback"),
        DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]),
        DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"),
        DeclareLaunchArgument("database_path", default_value=str(default_db)),
        DeclareLaunchArgument(
            "compact_depth", default_value="true", choices=["true", "false"],
            description="Store depth in millimeters using RVL compression",
        ),
```

```mermaid
flowchart LR
  N0["Stamped RGB-D observation"]
  N1["Head/camera transform"]
  N2["Base transform"]
  N3["Odometry transform"]
  N4["Map-frame point"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

Use `ros2 run tf2_ros tf2_echo map base_footprint` to inspect the transform on a compatible live graph. Discover actual frame names first. Compare transform and image time domains when RViz reports extrapolation.
