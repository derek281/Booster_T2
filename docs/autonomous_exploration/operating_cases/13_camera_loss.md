# Case 13 · Camera loss

## Expected behavior

Affected map/depth evidence ages out. Preview map freshness and physical depth checks are separate.

## Running component and callback evidence

[physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · See the node, inputs and outputs in the linked endpoint and source chapters.

## Diagnosis

Check image rates and compare receipt/stamp clocks. The [command reference](../31_COMPLETE_COMMAND_REFERENCE.md) identifies verified inspection commands.

## Additional work

Latch critical fault and require a fresh session before future hardware retry.

[Related chapter](../19_SAFETY_AND_COMMAND_AUTHORIZATION.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
