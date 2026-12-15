# Existing Sim-to-Real package

**Classification: PARTIALLY IMPLEMENTED.** The current ROS package is an observation recorder and preview tool plus a simulated scan state machine. It does not load the walking policy or initialize the SDK. Full system launch selects SIM, SHADOW or REAL for the capture node. REAL remains observation-only in this graph.

| File | Verified role |
| --- | --- |
| setup.py, setup.cfg, package.xml, resource marker | Register capture and stationary_scan executables and package dependencies |
| capture.py | Receive configured JointState; record SIM samples; validate and preview timed samples; compare with current SHADOW/REAL joint feedback |
| motion_file.py | Check schema/model/type, names/order, finite positions/velocities and timestamp monotonicity; save via atomic replacement |
| stationary_scan.py | Check Gazebo feedback, issue simulated yaw waypoints, wait for measured settling and fresh camera frames |
| full_system.launch.py | Select mode and inputs, optional Gazebo scanner, mapping, perception and frontier preview |
| tools/run_t2_walk.py | Validate MuJoCo/actuator order and policy period, apply simulator-only joint targets |
| booster_t2_ros_bridge | Separate C++ high-level vendor locomotion adapter and execution gates |

The package launch directory is currently empty. The package is started by the existing bringup package. Exact source is reproduced in [the line atlas](06_SOURCE_CODE_LINE_BY_LINE.md).
