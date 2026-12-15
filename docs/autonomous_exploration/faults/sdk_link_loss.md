# Fault · SDK communication loss

**What you see.** Downstream robot result is unknown even if ROS Twist continues. Bridge status/SDK trace and robot-side stop telemetry are needed.

**Read-only investigation.** Inspect bridge readiness and vendor communication evidence passively.

**Resolution and acceptance.** Validate firmware stop behavior on link loss before physical acceptance. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp) · [Related chapter](../15_BOOSTER_SDK_LOCOMOTION_INTERFACE.md)
