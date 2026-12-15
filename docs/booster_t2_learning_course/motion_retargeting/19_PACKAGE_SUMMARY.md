# Motion retargeting · Package Summary

Convert motion recorded on a human skeleton to a trajectory for a Booster model.

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

The local preview and batch paths generate or play trajectories. Physical gait, balance and contact execution require independent evidence.

Read these in order: [bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · [bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · [batch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py). Begin with the startup profile and follow the corresponding callback in the chosen runtime.

[Course index](../00_START_HERE.md)
