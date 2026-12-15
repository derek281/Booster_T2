# Perception · Entry Point And Launch Flow

Launch selects a camera and runtime. Subscription callbacks hand work to node-specific processing; inspect worker behavior before assuming each incoming frame is processed.

[ocr_perception.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py) · lines 22–31 in the inspected worktree.

```python
def generate_launch_description():

    # 01. Locate the installed package.

    package_share = Path(
        get_package_share_directory(
            "booster_t2_perception"
        )
    )

```

Read arguments and dependency checks before the first constructor. Distinguish launch actions from executable entry points and imported helpers.

[Course index](../00_START_HERE.md)
