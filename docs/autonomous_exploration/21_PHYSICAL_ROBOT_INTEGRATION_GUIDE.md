# Physical Robot Integration Guide

Use the ARM64 onboard installation guide and an isolated network. Verify actual firmware and SDK matrix, CPU architecture and ABI before building the bridge. Obtain the robot-side documentation for camera streams, head frames, available odometry, telemetry fault states and official stop response. Observe the actual ROS graph and confirm the source of each stream. The development workstation inventory does not prove the Jetson has those packages.

Proceed from Ethernet and ROS discovery to passive camera and state reception, stationary SLAM, and preview-only planning. Collect synchronized RGB, depth, CameraInfo, TF and occupancy samples. Review the outputs alongside a measured room layout. An operator-supervised hardware trial is a separate acceptance stage after the open failure modes and authority design are addressed.
[Complete Physical Startup Guide](22_COMPLETE_PHYSICAL_STARTUP_GUIDE.md) · [Offline Installation Guide](28_OFFLINE_INSTALLATION_GUIDE.md) · [Physical Validation Checklist](30_PHYSICAL_VALIDATION_CHECKLIST.md)

[physical_t2_onboard.md](../../Booster_T2/docs/physical_t2_onboard.md)

[Start here](00_START_HERE.md)
