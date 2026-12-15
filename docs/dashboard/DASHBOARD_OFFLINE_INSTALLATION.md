# Offline dashboard installation

Treat the Jetson as ARM64 Ubuntu 24.04 with ROS Kilted and Python 3.12 only after confirming the machine. On an online matching build environment, collect a pinned dependency closure for ROS and RTAB-Map, system libraries, and target-specific wheels for backend requirements. Verify hashes and target machine architecture offline. Keep the Node toolchain where you build the frontend or transfer the production dist directory. UI assets are served locally and do not require the npm registry at runtime.

The backend has no newly added Python or JavaScript dependencies for this repair. Local bridge compilation still needs installed ROS interfaces and the compatible native SDK. Match OpenCV and ROS ABI as specified by the package configuration. Review the offline inventories in the existing onboard guide. This workstation build did not certify the ARM64 bundle.

[Onboard ARM64 guide](../../Booster_T2/docs/physical_t2_onboard.md) · [Offline physical setup](../../Booster_T2/docs/physical_t2_offline.md)

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
