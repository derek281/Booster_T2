# Sim-to-Real · Required Background Knowledge

Use [03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md](../03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md), [06_ROS2_FUNDAMENTALS.md](../06_ROS2_FUNDAMENTALS.md), and [11_ROBOT_KINEMATICS_AND_TF.md](../11_ROBOT_KINEMATICS_AND_TF.md). For this course reason about the input type and frame before the processing stage.

Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs. A learned policy can be sensitive to each mismatch.

If a sensor reports 90 degrees and the model expects radians, multiply by π/180 to obtain π/2. A factor-of-57 error can pass a shape check.

[Course index](../00_START_HERE.md)
