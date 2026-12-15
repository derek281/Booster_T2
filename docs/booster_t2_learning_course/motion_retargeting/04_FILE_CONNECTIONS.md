# Motion retargeting · File Connections

Follow the installed entry point, then verify who constructs the receiver and who publishes matching data. Files listed together may run in separate processes.

[bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · [bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · [batch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py)

[bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · lines 10–19 in the inspected worktree.

```python
def generate_launch_description():
    """Declare an input BVH, a T2 model, and playback options."""
    return LaunchDescription([
        DeclareLaunchArgument(
            'bvh_path', default_value='', description='Path to one CMU BVH clip',
        ),
        DeclareLaunchArgument(
            'dataset_dir', default_value='',
            description='Local CMU dataset for the action browser',
        ),
```

[Course index](../00_START_HERE.md)
