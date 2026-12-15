# Interpackage integration troubleshooting

Bring up one authoritative sensor graph, a single SLAM profile, an observer dashboard and optional processing in stages. Successful package launches still require cross-package data and failure-propagation checks.

## Fault guides

- [INT-001 Integrated REAL is observation-only](faults/INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md) (P1)
- [INT-002 Integrated profile is missing its authoritative input provider](faults/INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md) (P1)
- [INT-003 Producer exits while panel stays online](faults/INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md) (P1)
- [ROS-001 Discovered message type is unavailable locally](faults/ROS-001_DISCOVERED_MESSAGE_TYPE_IS_UNAVAILABLE_LOCALLY.md) (P1)
- [ROS-002 QoS incompatible for a discovered stream](faults/ROS-002_QOS_INCOMPATIBLE_FOR_A_DISCOVERED_STREAM.md) (P1)
- [ROS-003 Simulation and hardware share an authoritative graph](faults/ROS-003_SIMULATION_AND_HARDWARE_SHARE_AN_AUTHORITATIVE_GRAPH.md) (P0)
- [ROS-004 Joystick device or topic supplies no usable samples](faults/ROS-004_JOYSTICK_DEVICE_OR_TOPIC_SUPPLIES_NO_USABLE_SAMPLES.md) (P1)
- [BLD-001 Sourced overlay selects stale package](faults/BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md) (P1)
- [BLD-002 SDK archive or loader dependency mismatch](faults/BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Profile handoff

| Producer | Boundary | Downstream check |
| --- | --- | --- |
| Native/ROS sensors | Stamped Image, CameraInfo and feedback | Monitor distinguishes publisher absence, stopped samples and payload/frame faults |
| Clock and TF authorities | Dynamic and static transforms | RTAB-Map can place each camera observation |
| RTAB-Map | OccupancyGrid and PointCloud2 | Planner and RViz get actual messages and correct frame |
| Sim2Real capture | Preview JointState and observation files | Visualization only; leave motion ownership outside this path |
| Frontier preview | Path, status and proposed Twist | Preview available while physical velocity output is disabled |
| Approved SDK bridge | Vendor execution request and feedback | Physical fall/stop readiness and ownership require separate commissioning |
