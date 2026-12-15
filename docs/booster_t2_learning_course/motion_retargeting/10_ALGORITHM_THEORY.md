# Motion retargeting · Algorithm Theory

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

A 30 Hz file advances one frame per 0.0333 s. Retiming to 60 Hz requires samples every 0.0167 s, with angular interpolation handled consistently.

[bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · lines 151–160 in the inspected worktree.

```python
def main(args=None):
    """Run the retargeting node as a GUI or headless preview."""
    with rclpy.init(args=args):
        node = BvhRetargetNode('bvh_retarget_node')
        try:
            node.configure()
            if node.dataset is not None:
                from .action_browser import run_action_browser

                run_action_browser(node)
```

[21_ALGORITHM_AND_EQUATION_REFERENCE.md](../21_ALGORITHM_AND_EQUATION_REFERENCE.md)

[Course index](../00_START_HERE.md)

## From hierarchy to robot joints

Start at read_bvh. The parser consumes a skeleton hierarchy and then the motion frame rows. The channel list determines how axis rotations are composed. For a parent and child separated by a fixed offset, forward kinematics rotates that offset with the parent orientation before translating it in the world frame. Swapping order changes the child position. Follow upper_body.py and lower_body.py for the separate target representations, then whole_body.py for their composition. Batch execution records solver/model provenance and preserves source clips alongside produced library output. A preview checks geometry and timing; balance and foot contact are separate control requirements.
