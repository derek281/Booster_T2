# Motion retargeting integration

BVH supplies a hierarchy, channels and frame time. Retargeting fits the target MuJoCo model's joints and publishes /booster_t2/retarget/joint_states for visualization. The whole-body module combines lower- and upper-body solutions, including their ordered names. To record it in SIM, set the capture joint_topic to that output in an isolated simulator domain. A JSON recording is an observed trajectory. It has no verified manufacturer execution semantics.

Qualification requires neutral pose matching, sign/unit calibration, exact joint ordering, limits, velocities, acceleration, contact/fall validation and a separately approved native interface. Inspect stopped previews and seeded clips before proceeding. Never use retarget preview as a physical command source.
