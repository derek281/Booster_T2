# sim_cart_pose.py

Estimate where the camera moved and assemble observations into a reusable map.

[Open the original source](../../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py) · worktree at HEAD ace1dbfcb216 plus local changes.

## Purpose and execution

Launch selects the input topics, time and odometry mode. An included RTAB-Map launch starts synchronization, mapping and optional visual odometry.

This file is the next implementation boundary to compare. The flow is a study sequence; inspect function and process ownership in the original.

```mermaid
flowchart LR
  N0["slam.launch"]
  N1["sim_cart_pose"]
  N2["Observed next boundary"]
  N0 --> N1 --> N2
```

## Original source excerpts

### Lines 14–18

```python
class SimCartPose(Node):
    def __init__(self):
        super().__init__("slam_cart_pose")
        self.broadcaster = TransformBroadcaster(self)
        self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,
```

### Lines 15–19

```python
    def __init__(self):
        super().__init__("slam_cart_pose")
        self.broadcaster = TransformBroadcaster(self)
        self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,
                                 qos_profile_sensor_data)
```

### Lines 18–22

```python
        self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,
                                 qos_profile_sensor_data)

    def receive_pose(self, message):
        for pose in message.transforms:
```

## Definitions to trace

| Line | Definition |
|---:|---|
| 14 | `class SimCartPose` |
| 15 | `def __init__` |
| 21 | `def receive_pose` |
| 39 | `def main` |

## Data, math and interpretation

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

With u=420, cx=320, fx=500 and Z=2 m, X=(420−320)×2/500=0.4 m.

The physical launch expects firmware camera streams and a matching frame chain. The cart preset can inject a Gazebo-derived pose prior, which changes how mapping error should be interpreted.

Use `rg -n` on the definitions above to locate callers, then inspect their conditions and parameter values. Compare the results with [callback study](../09_CALLBACK_EXECUTION_FLOW.md) and [algorithm mapping](../13_ALGORITHM_TO_SOURCE_CODE_MAPPING.md).
