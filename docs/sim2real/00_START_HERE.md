# Start here: Booster T2 Sim-to-Real

**Current classification: PARTIALLY IMPLEMENTED.** The checkout can record and preview observed joint motion, compare named feedback in SHADOW, run a simulated head scan, and plan autonomous routes. The existing C++ SDK bridge is separate. There is no validated path for replaying simulator joints on the physical T2.

The recommended architecture transfers verified **high-level walking intent** through the official vendor controller while commissioning sensor/state adaptation independently. This manual proposes a mock-only Python audit node, launch, configuration and tests, plus a standalone C++ teaching node. Use the verified [source trace](01_EXISTING_SIM2REAL_PACKAGE_ANALYSIS.md), [implementation methods](03_SIM2REAL_IMPLEMENTATION_METHODS.md), or [commissioning guide](25_PHYSICAL_ROBOT_INTEGRATION_GUIDE.md) as your entry point.

## Progress checklist

- [x] Inspect direct Sim-to-Real package and relevant launch, walking, retargeting and SDK callers.
- [x] Explain the current behavior, math and proposed architecture.
- [x] Document mock code, ROS wrapper, configuration, tests, C++ example and unapplied package diff.
- [x] Run seven pure-Python mock tests, check the proposed C++ source and package diff, and validate local documentation links.
- [ ] Run the proposed ROS fixture node after separate approval in an isolated simulated domain.
- [ ] Qualify robot-native source clocks, joint crosswalk, ARM64 deployment and official SDK compatibility on the target.
- [ ] Commission command ownership, vendor stop, loss/restart behavior and supported motion under approved supervision.

The source atlas gives verified direct-package coverage and selected integration dependencies. Refer to the earlier full project analysis for unrelated project modules. Simulation or mock evidence does not verify physical operation.

## Chapters

- [Existing Sim-to-Real package](01_EXISTING_SIM2REAL_PACKAGE_ANALYSIS.md)
- [Sim-to-Real fundamentals](02_SIM2REAL_FUNDAMENTALS.md)
- [Implementation methods](03_SIM2REAL_IMPLEMENTATION_METHODS.md)
- [System architecture](04_COMPLETE_SYSTEM_ARCHITECTURE.md)
- [Simulation versus physical interfaces](05_SIMULATION_AND_PHYSICAL_COMPARISON.md)
- [Line-by-line source atlas](06_SOURCE_CODE_LINE_BY_LINE.md)
- [File and function connections](07_FILE_AND_FUNCTION_CONNECTIONS.md)
- [ROS topics, services and actions](08_ROS2_TOPICS_SERVICES_AND_ACTIONS.md)
- [Booster SDK interface guide](09_BOOSTER_SDK_INTERFACE_GUIDE.md)
- [Physical state reception](10_PHYSICAL_ROBOT_STATE_RECEPTION.md)
- [Joint mapping and coordinate conversion](11_JOINT_MAPPING_AND_COORDINATE_CONVERSION.md)
- [Observation construction](12_OBSERVATION_CONSTRUCTION_GUIDE.md)
- [Action conversion](13_ACTION_CONVERSION_GUIDE.md)
- [Policy inference](14_POLICY_INFERENCE_GUIDE.md)
- [Control loop and timing](15_CONTROL_LOOP_AND_TIMING_GUIDE.md)
- [Motion retargeting integration](16_MOTION_RETARGETING_INTEGRATION.md)
- [Autonomous exploration integration](17_AUTONOMOUS_EXPLORATION_INTEGRATION.md)
- [Develop a new node step by step](18_SIM2REAL_NODE_DEVELOPMENT_STEP_BY_STEP.md)
- [Proposed Python implementation](19_COMPLETE_PYTHON_IMPLEMENTATION.md)
- [C++ implementation and comparison](20_CPP_IMPLEMENTATION_AND_COMPARISON.md)
- [Launch and configuration guide](21_LAUNCH_AND_CONFIGURATION_GUIDE.md)
- [Safety and command authorization](22_SAFETY_AND_COMMAND_AUTHORIZATION.md)
- [Mock SDK testing guide](23_MOCK_SDK_TESTING_GUIDE.md)
- [MuJoCo validation](24_MUJOCO_VALIDATION_GUIDE.md)
- [Physical robot integration](25_PHYSICAL_ROBOT_INTEGRATION_GUIDE.md)
- [Physical startup sequence](26_COMPLETE_PHYSICAL_STARTUP_GUIDE.md)
- [Dashboard integration](27_DASHBOARD_INTEGRATION_GUIDE.md)
- [Offline installation](28_OFFLINE_INSTALLATION_GUIDE.md)
- [Missing functionality and readiness](29_MISSING_FUNCTIONALITY_ANALYSIS.md)
- [Troubleshooting](30_TROUBLESHOOTING_GUIDE.md)
- [Command reference](31_COMPLETE_COMMAND_REFERENCE.md)
- [Create your own Sim-to-Real node](32_CREATE_YOUR_OWN_SIM2REAL_NODE.md)
- [Test and acceptance report](33_TESTING_AND_ACCEPTANCE_REPORT.md)
- [Project tree and proposed files](34_FINAL_PROJECT_FILE_TREE.md)
- [Mathematical checks and reproducible examples](algorithms/01_MATHEMATICAL_CHECKS.md)
- [Sim-to-Real failure triage](faults/01_SIM2REAL_FAILURE_TRIAGE.md)
- [Sixteen operating cases](operating_cases/01_OPERATING_CASES.md)
- [CMakeLists.txt](source_files/PROPOSED_CMakeLists_txt.md)
- [cpp_mock_audit.cpp](source_files/PROPOSED_cpp_mock_audit_cpp.md)
- [mock_audit.launch.py](source_files/PROPOSED_mock_audit_launch_py.md)
- [mock_audit.py](source_files/PROPOSED_mock_audit_py.md)
- [mock_audit.yaml](source_files/PROPOSED_mock_audit_yaml.md)
- [test_mock_audit.py](source_files/PROPOSED_test_mock_audit_py.md)
- [__init__.py](source_files/__init___py.md)
- [booster_t2_sim2real](source_files/booster_t2_sim2real.md)
- [capture.py](source_files/capture_py.md)
- [full_system.launch.py](source_files/full_system_launch_py.md)
- [motion_file.py](source_files/motion_file_py.md)
- [package.xml](source_files/package_xml.md)
- [run_t2_walk.py](source_files/run_t2_walk_py.md)
- [setup.cfg](source_files/setup_cfg.md)
- [setup.py](source_files/setup_py.md)
- [stationary_scan.py](source_files/stationary_scan_py.md)
