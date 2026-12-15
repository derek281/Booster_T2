# Motion retargeting · Entry Point And Launch Flow

Inspect the BVH hierarchy and channel order, solve for robot joints, then preview the motion in MuJoCo or load preprocessed data.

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

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
