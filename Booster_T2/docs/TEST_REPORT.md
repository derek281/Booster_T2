# Offline integration test report

| Check | Result |
| --- | --- |
| ROS 2 Kilted package build | `booster_t2_slam`, `booster_t2_native_adapter`, `booster_t2_sim2real` and `booster_t2_bringup` built in a dedicated local overlay |
| Launch and C++ read-only tooling | Integrated launch arguments loaded; the existing `booster_real_readonly_probe` CMake target built |
| Motion validation | Serialization round-trip, rejection of non-finite positions and rejection of wrong joint order passed |
| Integrated SIM, headless Gazebo | Camera and camera TF passed the input monitor. RTAB-Map published an occupancy grid with 12,740 cells |
| Stationary head scan | Gazebo yaw feedback converged through the configured viewpoints and the scan reported `COMPLETED` |
| Motion recording | The service saved 1,339 samples. The file loaded and passed structural validation |
| Physical command isolation | The integrated SIM test discovered no publisher on the physical teleop velocity topic |
| Existing physical frontier fixture | Synthetic map, pose, depth and permit inputs demonstrated motion gates in an isolated ROS domain with no SDK bridge |
| Physical robot trial | Pending hardware. The simulation did not validate physical joint compatibility or locomotion |

The build used `colcon build --packages-select booster_t2_slam booster_t2_native_adapter booster_t2_sim2real booster_t2_bringup` with the source, build, install and log paths separated in the local workspace.
The live probe used `rclpy` subscriptions to diagnostics and the occupancy grid and called the scan and recording Trigger services.

An initial probe compared a diagnostics byte constant with an integer. The
corrected probe waited for the readiness message and passed. During the
successful cart run RTAB-Map also reported ignored out-of-range depth pixels.
That diagnostic is separate from the original no-synchronized-data warning.
