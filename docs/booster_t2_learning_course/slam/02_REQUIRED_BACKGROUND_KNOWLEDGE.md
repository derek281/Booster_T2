# RGB-D SLAM · Required Background Knowledge

Use [03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md](../03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md), [06_ROS2_FUNDAMENTALS.md](../06_ROS2_FUNDAMENTALS.md), and [11_ROBOT_KINEMATICS_AND_TF.md](../11_ROBOT_KINEMATICS_AND_TF.md). For this course reason about the input type and frame before the processing stage.

An aligned depth pixel projects into meters using its focal lengths and principal point. Transform the point at the image stamp before accumulating it; graph optimization can revise previous poses.

With u=420, cx=320, fx=500 and Z=2 m, X=(420−320)×2/500=0.4 m.

[Course index](../00_START_HERE.md)
