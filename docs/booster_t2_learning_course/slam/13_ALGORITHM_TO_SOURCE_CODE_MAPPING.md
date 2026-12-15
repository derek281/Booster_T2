# RGB-D SLAM · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) · [rgbd_mapping.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) · [sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · [validate_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py)

[sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · lines 15–24 in the inspected worktree.

```python
    def __init__(self):
        super().__init__("slam_cart_pose")
        self.broadcaster = TransformBroadcaster(self)
        self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,
                                 qos_profile_sensor_data)

    def receive_pose(self, message):
        for pose in message.transforms:
            translation, rotation = pose.transform.translation, pose.transform.rotation
            if not all(isfinite(v) for v in (
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)
