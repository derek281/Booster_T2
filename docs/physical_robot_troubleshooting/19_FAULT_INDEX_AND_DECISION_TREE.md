# Fault index and decision trees

Start with the earliest failed dependency. For unexpected motion first follow the [manufacturer and site stop procedure](21_RECOVERY_AND_ROLLBACK_GUIDE.md).

## Robot connected but no ROS graph

1. Check the verified Ethernet route → [NET-001 Ethernet uses the wrong route or interface](faults/NET-001_ETHERNET_USES_THE_WRONG_ROUTE_OR_INTERFACE.md).
2. Compare WSL and native observer → [NET-002 Win10 WSL2 discovery differs from native Ethernet](faults/NET-002_WIN10_WSL2_DISCOVERY_DIFFERS_FROM_NATIVE_ETHERNET.md).
3. Inspect ROS and SDK domains independently → [DDS-001 ROS and native SDK discovery settings disagree](faults/DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md).

## Topics visible without messages

1. Check the installed message interface → [ROS-001 Discovered message type is unavailable locally](faults/ROS-001_DISCOVERED_MESSAGE_TYPE_IS_UNAVAILABLE_LOCALLY.md).
2. Compare endpoint QoS → [ROS-002 QoS incompatible for a discovered stream](faults/ROS-002_QOS_INCOMPATIBLE_FOR_A_DISCOVERED_STREAM.md).
3. Inspect source authority and timing → [ROS-003 Simulation and hardware share an authoritative graph](faults/ROS-003_SIMULATION_AND_HARDWARE_SHARE_AN_AUTHORITATIVE_GRAPH.md).

## SDK unavailable

1. Confirm native typed feedback → [SDK-001 Native DDS feedback mistaken for normalized ROS streams](faults/SDK-001_NATIVE_DDS_FEEDBACK_MISTAKEN_FOR_NORMALIZED_ROS_STREAMS.md).
2. Check mode and bridge disposition while disarmed → [SDK-002 Vendor mode or execution gate blocks control](faults/SDK-002_VENDOR_MODE_OR_EXECUTION_GATE_BLOCKS_CONTROL.md).

## Joystick exists without data

1. Identify vendor versus USB controller → [ROS-004 Joystick device or topic supplies no usable samples](faults/ROS-004_JOYSTICK_DEVICE_OR_TOPIC_SUPPLIES_NO_USABLE_SAMPLES.md).

## Dashboard unavailable or missing sensor values

1. Check localhost port ownership → [DASH-002 Local dashboard port already bound](faults/DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md).
2. Confirm real rather than mock status → [DASH-003 Mock UI badge mistaken for live telemetry](faults/DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md).
3. Inspect preview frame freshness → [DASH-004 RViz stream has no fresh capture](faults/DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md).

## Camera images absent, map blank or walking loses tracking

1. Check all RGB-D feeds → [SLAM-001 RTAB-Map has no synchronized RGB-D frames](faults/SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md).
2. Check alignment and calibration → [SLAM-002 Wrong camera calibration or depth alignment](faults/SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md).
3. Check database and fixed frame → [SLAM-003 Blank database path made RViz global frame unavailable](faults/SLAM-003_BLANK_DATABASE_PATH_MADE_RVIZ_GLOBAL_FRAME_UNAVAILABLE.md).
4. Check native RViz cloud display → [SLAM-005 RViz fixed frame or cloud QoS does not match](faults/SLAM-005_RVIZ_FIXED_FRAME_OR_CLOUD_QOS_DOES_NOT_MATCH.md).
5. Check odometry and mechanical head TF → [TF-001 Head extrinsics or TF authority are incorrect](faults/TF-001_HEAD_EXTRINSICS_OR_TF_AUTHORITY_ARE_INCORRECT.md).

## Inference fails or detections stay empty

1. Verify JetPack/ABI backend → [PER-001 CUDA inference backend incompatible with JetPack](faults/PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md).
2. Check input routing → [PER-002 YOLO or OCR wired to wrong RGB source](faults/PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md).
3. Compare positive and negative fixtures → [PER-003 Model starts but detections remain empty or mislabeled](faults/PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md).

## Retarget or Sim2Real results look wrong

1. Validate input assets → [RET-001 BVH input or MuJoCo asset is missing](faults/RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md).
2. Verify read-only joint crosswalk → [RET-002 Simulated axes or limits diverge from hardware](faults/RET-002_SIMULATED_AXES_OR_LIMITS_DIVERGE_FROM_HARDWARE.md).
3. Inspect SHADOW clock and input age → [SIM-002 SHADOW watches receipt age rather than source age](faults/SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md).

## Navigation no path, no goal or no motion

1. Check grid and footprint clearance → [EXP-002 No reachable frontier or stale occupancy](faults/EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md).
2. Inspect lack of progress → [EXP-003 Stalled exploration stays halted](faults/EXP-003_STALLED_EXPLORATION_STAYS_HALTED.md).
3. Identify whether REAL is passive → [INT-001 Integrated REAL is observation-only](faults/INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md).

## Conflicting commands, unexpected stop or communication loss

1. Inspect all ownership sources while disarmed → [SAFE-001 Publisher count is not global command arbitration](faults/SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md).
2. Follow independent vendor loss recovery → [SAFE-002 SDK communication loss prevents confirming software stop](faults/SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md).
3. Review startup arming → [DASH-001 ROS dashboard wrapper requests physical execution](faults/DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md).

## High load or simulation-to-hardware mismatch

1. Measure passive resource pressure → [PERF-001 SLAM plus perception saturation degrades freshness](faults/PERF-001_SLAM_PLUS_PERCEPTION_SATURATION_DEGRADES_FRESHNESS.md).
2. Check installed target ABI and overlay → [ENV-001 Wrong CPU or OS target](faults/ENV-001_WRONG_CPU_OR_OS_TARGET.md).
3. Recheck actual physical sensor providers → [INT-002 Integrated profile is missing its authoritative input provider](faults/INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md).

## All faults

- [ENV-001 Wrong CPU or OS target](faults/ENV-001_WRONG_CPU_OR_OS_TARGET.md)
- [ENV-002 Python extension or wheel ABI mismatch](faults/ENV-002_PYTHON_EXTENSION_OR_WHEEL_ABI_MISMATCH.md)
- [OFF-001 Offline apt bundle missing dependency closure](faults/OFF-001_OFFLINE_APT_BUNDLE_MISSING_DEPENDENCY_CLOSURE.md)
- [OFF-002 Offline models or calibration files omitted](faults/OFF-002_OFFLINE_MODELS_OR_CALIBRATION_FILES_OMITTED.md)
- [BLD-001 Sourced overlay selects stale package](faults/BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md)
- [BLD-002 SDK archive or loader dependency mismatch](faults/BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md)
- [NET-001 Ethernet uses the wrong route or interface](faults/NET-001_ETHERNET_USES_THE_WRONG_ROUTE_OR_INTERFACE.md)
- [NET-002 Win10 WSL2 discovery differs from native Ethernet](faults/NET-002_WIN10_WSL2_DISCOVERY_DIFFERS_FROM_NATIVE_ETHERNET.md)
- [DDS-001 ROS and native SDK discovery settings disagree](faults/DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md)
- [DDS-002 CycloneDDS participant index allocation failed](faults/DDS-002_CYCLONEDDS_PARTICIPANT_INDEX_ALLOCATION_FAILED.md)
- [ROS-001 Discovered message type is unavailable locally](faults/ROS-001_DISCOVERED_MESSAGE_TYPE_IS_UNAVAILABLE_LOCALLY.md)
- [ROS-002 QoS incompatible for a discovered stream](faults/ROS-002_QOS_INCOMPATIBLE_FOR_A_DISCOVERED_STREAM.md)
- [ROS-003 Simulation and hardware share an authoritative graph](faults/ROS-003_SIMULATION_AND_HARDWARE_SHARE_AN_AUTHORITATIVE_GRAPH.md)
- [ROS-004 Joystick device or topic supplies no usable samples](faults/ROS-004_JOYSTICK_DEVICE_OR_TOPIC_SUPPLIES_NO_USABLE_SAMPLES.md)
- [SDK-001 Native DDS feedback mistaken for normalized ROS streams](faults/SDK-001_NATIVE_DDS_FEEDBACK_MISTAKEN_FOR_NORMALIZED_ROS_STREAMS.md)
- [SDK-002 Vendor mode or execution gate blocks control](faults/SDK-002_VENDOR_MODE_OR_EXECUTION_GATE_BLOCKS_CONTROL.md)
- [DASH-001 ROS dashboard wrapper requests physical execution](faults/DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md)
- [DASH-002 Local dashboard port already bound](faults/DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md)
- [DASH-003 Mock UI badge mistaken for live telemetry](faults/DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md)
- [DASH-004 RViz stream has no fresh capture](faults/DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md)
- [SLAM-001 RTAB-Map has no synchronized RGB-D frames](faults/SLAM-001_RTAB_MAP_HAS_NO_SYNCHRONIZED_RGB_D_FRAMES.md)
- [SLAM-002 Wrong camera calibration or depth alignment](faults/SLAM-002_WRONG_CAMERA_CALIBRATION_OR_DEPTH_ALIGNMENT.md)
- [SLAM-003 Blank database path made RViz global frame unavailable](faults/SLAM-003_BLANK_DATABASE_PATH_MADE_RVIZ_GLOBAL_FRAME_UNAVAILABLE.md)
- [SLAM-004 Odometry profile mismatches available inputs](faults/SLAM-004_ODOMETRY_PROFILE_MISMATCHES_AVAILABLE_INPUTS.md)
- [SLAM-005 RViz fixed frame or cloud QoS does not match](faults/SLAM-005_RVIZ_FIXED_FRAME_OR_CLOUD_QOS_DOES_NOT_MATCH.md)
- [SLAM-006 Localization database absent or incompatible](faults/SLAM-006_LOCALIZATION_DATABASE_ABSENT_OR_INCOMPATIBLE.md)
- [TF-001 Head extrinsics or TF authority are incorrect](faults/TF-001_HEAD_EXTRINSICS_OR_TF_AUTHORITY_ARE_INCORRECT.md)
- [TF-002 Physical sensors use mixed simulated or wall clock](faults/TF-002_PHYSICAL_SENSORS_USE_MIXED_SIMULATED_OR_WALL_CLOCK.md)
- [PER-001 CUDA inference backend incompatible with JetPack](faults/PER-001_CUDA_INFERENCE_BACKEND_INCOMPATIBLE_WITH_JETPACK.md)
- [PER-002 YOLO or OCR wired to wrong RGB source](faults/PER-002_YOLO_OR_OCR_WIRED_TO_WRONG_RGB_SOURCE.md)
- [PER-003 Model starts but detections remain empty or mislabeled](faults/PER-003_MODEL_STARTS_BUT_DETECTIONS_REMAIN_EMPTY_OR_MISLABELED.md)
- [RET-001 BVH input or MuJoCo asset is missing](faults/RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md)
- [RET-002 Simulated axes or limits diverge from hardware](faults/RET-002_SIMULATED_AXES_OR_LIMITS_DIVERGE_FROM_HARDWARE.md)
- [SIM-001 Sim2Real files are visualization observations only](faults/SIM-001_SIM2REAL_FILES_ARE_VISUALIZATION_OBSERVATIONS_ONLY.md)
- [SIM-002 SHADOW watches receipt age rather than source age](faults/SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md)
- [EXP-001 Forward depth gate cannot verify falls or blind spots](faults/EXP-001_FORWARD_DEPTH_GATE_CANNOT_VERIFY_FALLS_OR_BLIND_SPOTS.md)
- [EXP-002 No reachable frontier or stale occupancy](faults/EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md)
- [EXP-003 Stalled exploration stays halted](faults/EXP-003_STALLED_EXPLORATION_STAYS_HALTED.md)
- [SAFE-001 Publisher count is not global command arbitration](faults/SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md)
- [SAFE-002 SDK communication loss prevents confirming software stop](faults/SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md)
- [SAFE-003 Restart or reconnect retains unexpected motion authority](faults/SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md)
- [PERF-001 SLAM plus perception saturation degrades freshness](faults/PERF-001_SLAM_PLUS_PERCEPTION_SATURATION_DEGRADES_FRESHNESS.md)
- [PERF-002 Disk exhaustion or permissions prevent map persistence](faults/PERF-002_DISK_EXHAUSTION_OR_PERMISSIONS_PREVENT_MAP_PERSISTENCE.md)
- [INT-001 Integrated REAL is observation-only](faults/INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md)
- [INT-002 Integrated profile is missing its authoritative input provider](faults/INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md)
- [INT-003 Producer exits while panel stays online](faults/INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md)

## Additional command and data handoff checks

- [DASH-005](faults/DASH-005_BACKEND_ONLY_STILL_REGISTERS_COMMAND_PUBLISHERS.md) Backend only still registers command publishers
- [SAFE-004](faults/SAFE-004_EXECUTE_AND_DEADMAN_STATE_HAVE_NO_INDEPENDENT_EXPIRY.md) Execute and deadman state have no independent expiry
- [SAFE-005](faults/SAFE-005_SDK_CALL_CAN_DELAY_BRIDGE_WATCHDOG.md) Sdk call can delay bridge watchdog
- [EXP-004](faults/EXP-004_MALFORMED_GRID_CAN_RAISE_IN_MAP_CALLBACK.md) Malformed grid can raise in map callback
- [EXP-005](faults/EXP-005_STOPPED_EXPLORER_CAN_LEAVE_RETAINED_ROUTE_VISIBLE.md) Stopped explorer can leave retained route visible
