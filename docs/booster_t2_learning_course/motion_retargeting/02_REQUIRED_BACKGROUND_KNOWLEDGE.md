# Motion retargeting · Required Background Knowledge

Use [03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md](../03_PYTHON_PROGRAMMING_FOR_THIS_PROJECT.md), [06_ROS2_FUNDAMENTALS.md](../06_ROS2_FUNDAMENTALS.md), and [11_ROBOT_KINEMATICS_AND_TF.md](../11_ROBOT_KINEMATICS_AND_TF.md). For this course reason about the input type and frame before the processing stage.

Parent and child transforms compose in hierarchy order. Robot joint limits and model geometry restrict the solution; visual agreement in a viewer says little about support forces.

A 30 Hz file advances one frame per 0.0333 s. Retiming to 60 Hz requires samples every 0.0167 s, with angular interpolation handled consistently.

[Course index](../00_START_HERE.md)
