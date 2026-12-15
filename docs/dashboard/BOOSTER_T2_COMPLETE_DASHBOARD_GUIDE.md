# Booster T2 complete dashboard guide

The dashboard is a local operation and observation console. Use the Simulation profile for virtual walking, and ROS monitoring for a physical robot. Physical integration remains subject to the separate acceptance checklist.


## 1. Introduction

The dashboard renders robot state, camera data, mapping products and project interfaces. Its behavior comes from the selected backend profile, robot identity and live evidence.

## 2. Architecture

The repaired launcher starts only the dashboard backend. The browser communicates with a robot-scoped API and the existing ROS manager. See [architecture](DASHBOARD_ARCHITECTURE.md).

## 3. File tree

Dashboard code lives under Booster_T2/dashboard with frontend, backend, scripts and staged documentation. The [source guide](DASHBOARD_SOURCE_CODE_GUIDE.md) maps the major files.

## 4. Frontend

React pages use typed API clients, robot-scoped stores, and one telemetry WebSocket. A profile label distinguishes generated, virtual, and physical observations.

## 5. Backend

FastAPI attaches runtime adapters during startup and shuts down local resources during teardown. API error and availability fields are part of the interface. [API reference](DASHBOARD_API_REFERENCE.md).

## 6. ROS 2

A single manager owns the dashboard node. Subscriptions attach to verified project outputs. [ROS 2 reference](DASHBOARD_ROS2_INTERFACE_REFERENCE.md).

## 7. Booster SDK

Official SDK-backed locomotion and action methods remain under the native bridge and existing backend safety policy. The dashboard launcher does not start that bridge.

## 8. Virtual operation

Use the simulator and dashboard commands in the [virtual guide](DASHBOARD_VIRTUAL_ROBOT_GUIDE.md).

## 9. Physical connection

Start with Ethernet and firmware topic discovery. [Physical guide](DASHBOARD_PHYSICAL_ROBOT_GUIDE.md).

## 10. Physical monitoring

Start in --ros, use Sensors and mapping, and compare reported values with live samples on the correct graph.

## 11. Pages and controls

Use the [functionality register](DASHBOARD_FUNCTIONALITY_REGISTER.md) for every grouped control and its evidence. Overview summarizes state; Teleoperation manages drive; Motions contains action and library controls; Sensors presents observations; Safety exposes gates; Perception and Faces manage vision and identity; Navigation displays maps and goals; Simulation displays and controls the virtual scene; Manipulation and AI depend on capabilities; Replay is screen-only; Logs are bounded; Settings manage supported config and identity.

## 12. Cameras

Use actual Camera topics with the correct type, encoding and DDS sources. Captured simulator windows and raw ROS camera subscriptions are separate data paths.

## 13. Teleoperation

Simulation controls use the virtual walker command owner. Existing robot controls require their own explicit startup/authority. Read-only monitoring presents no teleop command path.

## 14. Motion library

Configure DASHBOARD_RETARGET_LIBRARY for batch output. Select a clip to see metadata and a command that opens the existing MuJoCo standalone preview.

## 15. SLAM

Use Navigation to inspect the dashboard-owned mapping session, select files and save named maps. Treat external mapping graphs and Gazebo maps as separate coordinate systems.

## 16. Perception

Existing switches manage image-processing functions. The OCR card observes the standalone OCR node through ROS and reports fresh results or waiting.

## 17. Sim-to-Real

The simulated stationary scan status appears when its real ROS producer runs. No dedicated run/capture or actuator control is introduced.

## 18. Navigation

Gazebo goals are versioned against its virtual session. Set a mapped point and start, pause, resume or cancel. The physical map remains observational here.

## 19. Exploration

View state, coverage and route count from the physical frontier publisher. Its path is not overlaid on a different mapping runtime. [Exploration audit](../autonomous_exploration/00_START_HERE.md).

## 20. Safety

Use the visible profile, identity, stale data, and execution status together. Read authorizations and runtime facts, do not infer motion readiness from camera frames.

## 21. Settings

The schema controls editable and protected fields. Switch profile by restarting the backend using its command-line profile.

## 22. Commands

[Virtual startup and shutdown](DASHBOARD_VIRTUAL_ROBOT_GUIDE.md) · [Physical monitoring](DASHBOARD_PHYSICAL_ROBOT_GUIDE.md) · [Topic diagnostics](DASHBOARD_ROS2_INTERFACE_REFERENCE.md).

## 23. Offline installation

[Install from architecture-matched artifacts](DASHBOARD_OFFLINE_INSTALLATION.md).

## 24. Source code

Read the [source guide](DASHBOARD_SOURCE_CODE_GUIDE.md) and [API reference](DASHBOARD_API_REFERENCE.md) together.

## 25. Troubleshooting

Start with the [fault index](DASHBOARD_TROUBLESHOOTING.md).

## 26. Testing

See the [test and integration report](DASHBOARD_TEST_REPORT.md) and its manual browser procedure.

## 27. Physical checklist

[Physical acceptance and stop conditions](DASHBOARD_PHYSICAL_VALIDATION_CHECKLIST.md).

## 28. Add a feature

[Development tutorial](DASHBOARD_DEVELOPMENT_TUTORIAL.md).

## 29. Final file tree

[Repository inventory](../booster_t2_learning_course/reference/PROJECT_FILE_TREE.md) and [dashboard source guide](DASHBOARD_SOURCE_CODE_GUIDE.md).

## Supporting documents

- [Dashboard architecture](DASHBOARD_ARCHITECTURE.md)
- [Dashboard source code guide](DASHBOARD_SOURCE_CODE_GUIDE.md)
- [Dashboard API reference](DASHBOARD_API_REFERENCE.md)
- [ROS 2 interface reference](DASHBOARD_ROS2_INTERFACE_REFERENCE.md)
- [Virtual Booster T2 guide](DASHBOARD_VIRTUAL_ROBOT_GUIDE.md)
- [Physical Booster T2 monitoring guide](DASHBOARD_PHYSICAL_ROBOT_GUIDE.md)
- [Offline dashboard installation](DASHBOARD_OFFLINE_INSTALLATION.md)
- [Physical validation checklist](DASHBOARD_PHYSICAL_VALIDATION_CHECKLIST.md)
- [Dashboard troubleshooting](DASHBOARD_TROUBLESHOOTING.md)
- [Add and test a dashboard feature](DASHBOARD_DEVELOPMENT_TUTORIAL.md)
- [Dashboard repair report](DASHBOARD_REPAIR_REPORT.md)
- [Dashboard test and integration report](DASHBOARD_TEST_REPORT.md)
- [Dashboard development progress](DASHBOARD_DEVELOPMENT_PROGRESS.md)
- [Functionality register](DASHBOARD_FUNCTIONALITY_REGISTER.md)

## Individual fault guides

- [Port already in use](faults/PORT_IN_USE.md)
- [Virtual streams unavailable](faults/NO_VIRTUAL_STREAM.md)
- [Monitoring profile refuses motion](faults/MONITORING_COMMAND_REFUSED.md)
- [Motion library unavailable](faults/RETARGET_LIBRARY_UNAVAILABLE.md)
- [DDS participant allocation failed](faults/DDS_PARTICIPANT_ALLOCATION.md)
