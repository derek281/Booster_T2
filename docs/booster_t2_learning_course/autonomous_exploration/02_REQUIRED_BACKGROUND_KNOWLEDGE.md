# Autonomous exploration · Required Background Knowledge

Use [03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md](../03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md), [06_ROS2_FUNDAMENTALS.md](../06_ROS2_FUNDAMENTALS.md), and [11_ROBOT_KINEMATICS_AND_TF.md](../11_ROBOT_KINEMATICS_AND_TF.md). For this course reason about the input type and frame before the processing stage.

Distance to obstacles restricts the admissible grid. Track unknown cells as missing evidence. Map-based planning still needs current obstacle and localization checks.

At 0.05 m per cell, 0.45 m is nine cells along an axis. A corridor with less usable width can lose its connected free region after inflation.

[Course index](../00_START_HERE.md)
