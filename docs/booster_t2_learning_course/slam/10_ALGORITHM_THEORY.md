# RGB-D SLAM · Algorithm Theory

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

With u=420, cx=320, fx=500 and Z=2 m, X=(420−320)×2/500=0.4 m.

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

## Odometry choices and graph updates

In slam.launch.py, the odometry selection is converted into launch values and only rgbd selects local visual odometry for this profile. The RGB-D mapping wrapper explicitly passes icp_odometry=false to its external include. To distinguish that setting from an ICP test or reference profile, inspect the installed graph of the exact launch used. A simulated pose prior supplies base motion from the simulator and can remove an odometry error source from a mapping experiment. A physical system needs a verified pose source with frame, cadence and availability evidence.

If a camera rotates by 20° while a depth point is pending, using a current transform instead of the capture-time transform moves the point around the wrong pose. Over a run this can look like wall fans or repeated surfaces. Start diagnosis at camera and TF stamps before adjusting the occupancy thresholds or loop-closure parameters. RTAB-Map's optimization is external. The local control surface is the launch configuration and database lifecycle.
