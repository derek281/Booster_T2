# Motion retargeting · Algorithm To Source Code Mapping

Identify the implementation boundary for the computation. The named algorithms are taught in the shared reference, while the source below shows local routing or processing.

[bvh_retarget.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py) · [bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py) · [bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py) · [batch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py)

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
