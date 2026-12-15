# Booster SDK troubleshooting

The bundled native probe reads vendor LowState, BatteryState and Odometer using its selected interface and domain. ROS message contracts are separate. Verify native feedback and manufacturer-supported robot state before any discussion of motion capability.

## Fault guides

- [SDK-001 Native DDS feedback mistaken for normalized ROS streams](faults/SDK-001_NATIVE_DDS_FEEDBACK_MISTAKEN_FOR_NORMALIZED_ROS_STREAMS.md) (P1)
- [SDK-002 Vendor mode or execution gate blocks control](faults/SDK-002_VENDOR_MODE_OR_EXECUTION_GATE_BLOCKS_CONTROL.md) (P0)
- [BLD-001 Sourced overlay selects stale package](faults/BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md) (P1)
- [BLD-002 SDK archive or loader dependency mismatch](faults/BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md) (P1)
- [SAFE-001 Publisher count is not global command arbitration](faults/SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md) (P0)
- [SAFE-002 SDK communication loss prevents confirming software stop](faults/SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md) (P0)
- [SAFE-003 Restart or reconnect retains unexpected motion authority](faults/SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md) (P0)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

[Booster C++ SDK overview](https://doc-dev.booster.tech/docs/developer-guide/cpp/sdk-overview/)

## Verified code interfaces

- `rt/low_state` and `rt/battery_state` appear in the existing native read-only probe. `kTopicOdometerState` resolves to `rt/odometer_state` in the bundled SDK.
- `booster_sdk_locomotion_backend.cpp` is the C++ high-level motion adapter. The ROS bridge performs separate SDK readiness, execute, deadman and watchdog checks before issuing a supported request.
- The onboard firmware's actual network endpoints, message rates, motor indexing, safety input state and behavior under disconnect are unverified. A vendor probe proposed for the approved passive stage must be the read-only executable and run only after the robot/network owner authorizes the connection.
