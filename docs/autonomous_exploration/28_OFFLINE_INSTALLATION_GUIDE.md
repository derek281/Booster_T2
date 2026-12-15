# Offline Installation Guide

The intended target is Ubuntu 24.04 Noble / ROS 2 Kilted / Python 3.12 / ARM64. This audit ran on x86_64 with local Kilted. The local .booster-runtime/onboard-arm64 directory contains a source archive, checksums and package manifests. Its ARM64 deb list shows python3-numpy and TF packages; its wheel list includes an aarch64 cp312 NumPy wheel. The examined lists did not show RTAB-Map, Nav2 or SciPy. Installed AMD64 packages on the audit host included NumPy 1:1.26.4+ds-6ubuntu1, SciPy 1.11.4-6build1, RTAB-Map core 0.23.14 and ROS wrappers 0.23.13. These are recorded workstation versions, not ARM64 pins. A separate offline collection could contain these; verify your actual media.

| Requirement | Candidate package or artifact |
|---|---|
| SLAM | ros-kilted-rtabmap-ros with its resolved dependencies |
| Planner preview | ros-kilted-nav2-planner, ros-kilted-nav2-navfn-planner, ros-kilted-nav2-lifecycle-manager, ros-kilted-nav2-msgs |
| ROS and TF | Kilted base, rclpy, nav/geometry/sensor/std message packages, std_srvs, tf2-ros and visualization dependencies used by target |
| Grid math | python3-numpy and python3-scipy, or interpreter-compatible ARM64 packages |
| SDK and bridge | Official SDK ARM64 build, matched C++ ABI and headers, required DDS/native shared libraries |
| Optional UI | python3-tk and RViz only where the UI is actually used |

Use a matching online ARM64 Noble/Kilted package environment to resolve the exact versions and transitive dependencies from the target package baseline. Record repository snapshot, apt candidate version, Architecture and SHA-256. Transfer the complete signed/hashed bundle plus source archive to the offline PC, then verify and install following the onboard offline guide. An archive inventory is not blanket evidence of dependency closure. For wheels, check cp312 or abi3 compatibility, aarch64 tag and required manylinux/glibc baseline. Never mix AMD64 dependencies into the target root.

[physical_t2_onboard.md](../../Booster_T2/docs/physical_t2_onboard.md) · [physical_t2_offline.md](../../Booster_T2/docs/physical_t2_offline.md)

[Start here](00_START_HERE.md)
