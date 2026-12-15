# Final deployment checklist

PASS is local evidence only where stated. BLOCKED means the gate cannot be cleared in this audit.

| Item | Verification | Expected result | Status | Fault |
| --- | --- | --- | --- | --- |
| OS and architecture | `uname -m; dpkg --print-architecture` | Onboard aarch64 / arm64 | **BLOCKED** | [ENV-001 Wrong CPU or OS target](faults/ENV-001_WRONG_CPU_OR_OS_TARGET.md) |
| Local Python baseline | `/usr/bin/python3 --version` | Python 3.12.3 on inspected workstation | **PASS** | [ENV-002 Python extension or wheel ABI mismatch](faults/ENV-002_PYTHON_EXTENSION_OR_WHEEL_ABI_MISMATCH.md) |
| Target Python and wheels | `python3 -m pip debug --verbose` | Matching target tags | **BLOCKED** | [ENV-002 Python extension or wheel ABI mismatch](faults/ENV-002_PYTHON_EXTENSION_OR_WHEEL_ABI_MISMATCH.md) |
| ROS 2 local RTAB-Map packages | `dpkg-query -W ros-kilted-rtabmap-slam` | Installed workstation APT record | **PASS** | [BLD-001 Sourced overlay selects stale package](faults/BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md) |
| SDK and DDS | `Print approved domain and interface settings` | Native and ROS observations independently verified | **BLOCKED** | [DDS-001 ROS and native SDK discovery settings disagree](faults/DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md) |
| Offline artifacts | `sha256sum -c /path/to/bundle.sha256` | Approved complete manifest | **PENDING** | [OFF-001 Offline apt bundle missing dependency closure](faults/OFF-001_OFFLINE_APT_BUNDLE_MISSING_DEPENDENCY_CLOSURE.md) |
| Robot Ethernet | `ip route get ROBOT_IP` | Verified interface and route | **BLOCKED** | [NET-001 Ethernet uses the wrong route or interface](faults/NET-001_ETHERNET_USES_THE_WRONG_ROUTE_OR_INTERFACE.md) |
| Camera and IMU | `ros2 topic list -t` | Verified real sensor interfaces | **BLOCKED** | [SDK-001 Native DDS feedback mistaken for normalized ROS streams](faults/SDK-001_NATIVE_DDS_FEEDBACK_MISTAKEN_FOR_NORMALIZED_ROS_STREAMS.md) |
| Joint states | `ros2 topic info -v DISCOVERED_JOINT_TOPIC` | Typed and current feedback | **BLOCKED** | [SIM-002 SHADOW watches receipt age rather than source age](faults/SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md) |
| TF and odometry | `ros2 run tf2_ros tf2_echo map base_footprint` | Verified continuous chain | **BLOCKED** | [TF-001 Head extrinsics or TF authority are incorrect](faults/TF-001_HEAD_EXTRINSICS_OR_TF_AUTHORITY_ARE_INCORRECT.md) |
| Dashboard wrapper passive default | `rg -n physical_execution_enabled Booster_T2/dashboard/scripts/start_dashboard.sh` | Passive profile starts no motion-enabled bridge | **FAIL** | [DASH-001 ROS dashboard wrapper requests physical execution](faults/DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md) |
| Hardware SLAM | `ros2 topic info -v /rtabmap/map` | Fresh grid under passive sensor input | **BLOCKED** | [SLAM-001 RTAB-Map has no synchronized RGB-D frames](faults/SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md) |
| Perception | `ros2 node list then known fixture` | Correct model and camera results | **PENDING** | [PER-001 CUDA inference backend incompatible with JetPack](faults/PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md) |
| Retargeting | `ros2 launch booster_t2_retarget bvh_retarget.launch.py --show-args` | Verified offline assets and preview only | **PENDING** | [RET-001 BVH input or MuJoCo asset is missing](faults/RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md) |
| Sim2Real physical execution | `Review capture schema and gateway approval` | No unauthorized trajectory playback | **BLOCKED** | [SIM-001 Sim2Real files are visualization observations only](faults/SIM-001_SIM2REAL_FILES_ARE_VISUALIZATION_OBSERVATIONS_ONLY.md) |
| Exploration and integration | `Read autonomy status and RViz path` | Reachable preview and validated hold/stop logic | **BLOCKED** | [EXP-002 No reachable frontier or stale occupancy](faults/EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md) |
| Safety and physical recovery | `Manufacturer-approved procedure and signed commissioning record` | Independent stop and ownership verified | **BLOCKED** | [SAFE-002 SDK communication loss prevents confirming software stop](faults/SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md) |
| Performance | `free -h; df -h; inspect rates` | Target observation load within measured bounds | **BLOCKED** | [PERF-001 SLAM plus perception saturation degrades freshness](faults/PERF-001_SLAM_PLUS_PERCEPTION_SATURATION_DEGRADES_FRESHNESS.md) |

**Observation boundary.** The backend-only script avoids starting a bridge process, while its normal ROS adapter still advertises command writers. For a command-free commissioning graph use a verified passive CLI/RViz profile. See [DASH-005](faults/DASH-005_BACKEND_ONLY_STILL_REGISTERS_COMMAND_PUBLISHERS.md).
