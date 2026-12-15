# ROS 2 communication troubleshooting

A topic list proves discovery only. Check publisher identity, type and offered versus requested QoS, then verify timestamp freshness and frame routing. Color, depth and calibration need to be considered separately.

## Fault guides

- [ROS-001 Discovered message type is unavailable locally](faults/ROS-001_DISCOVERED_MESSAGE_TYPE_IS_UNAVAILABLE_LOCALLY.md) (P1)
- [ROS-002 QoS incompatible for a discovered stream](faults/ROS-002_QOS_INCOMPATIBLE_FOR_A_DISCOVERED_STREAM.md) (P1)
- [ROS-003 Simulation and hardware share an authoritative graph](faults/ROS-003_SIMULATION_AND_HARDWARE_SHARE_AN_AUTHORITATIVE_GRAPH.md) (P0)
- [ROS-004 Joystick device or topic supplies no usable samples](faults/ROS-004_JOYSTICK_DEVICE_OR_TOPIC_SUPPLIES_NO_USABLE_SAMPLES.md) (P1)
- [DDS-001 ROS and native SDK discovery settings disagree](faults/DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md) (P1)
- [DDS-002 CycloneDDS participant index allocation failed](faults/DDS-002_CYCLONEDDS_PARTICIPANT_INDEX_ALLOCATION_FAILED.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

[ROS 2 Kilted QoS compatibility](https://docs.ros.org/en/kilted/Concepts/Intermediate/About-Quality-of-Service-Settings.html)
