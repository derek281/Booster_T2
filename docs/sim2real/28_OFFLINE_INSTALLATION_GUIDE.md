# Offline installation

Build from an approved Ubuntu Noble ARM64/JetPack staging environment. Use ROS 2 Kilted, measured CPython ABI and target SDK archive. Inventory ROS interface packages, Python dependencies, native runtime libraries, model/mesh/calibration assets, version pins and hashes. Copy both the tested bundle and a rollback overlay. Keep AMD64 WSL virtual environments and binaries separate.

Use offline dependency simulation and platform-compatible wheels before installation. Source the correct underlay and then the target overlay. Run import and passive-node fixtures on matching hardware under separate authorization. See [onboard installation](../../Booster_T2/docs/physical_t2_onboard.md) and [offline preparation](../../Booster_T2/docs/physical_t2_offline.md).
