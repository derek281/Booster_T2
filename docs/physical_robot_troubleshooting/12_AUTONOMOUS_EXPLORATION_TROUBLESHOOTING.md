# Autonomous exploration troubleshooting

The frontier planner requires a fresh occupancy grid and localization, selects a reachable known-free approach and publishes a preview path. Hardware delivery is separately gated; the preview is appropriate until the physical safety case is qualified.

## Fault guides

- [EXP-001 Forward depth gate cannot verify falls or blind spots](faults/EXP-001_FORWARD_DEPTH_GATE_CANNOT_VERIFY_FALLS_OR_BLIND_SPOTS.md) (P0)
- [EXP-002 No reachable frontier or stale occupancy](faults/EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md) (P1)
- [EXP-003 Stalled exploration stays halted](faults/EXP-003_STALLED_EXPLORATION_STAYS_HALTED.md) (P2)
- [SAFE-001 Publisher count is not global command arbitration](faults/SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md) (P0)
- [SAFE-002 SDK communication loss prevents confirming software stop](faults/SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md) (P0)
- [SAFE-003 Restart or reconnect retains unexpected motion authority](faults/SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md) (P0)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Route, permission and stop are separate checks

1. Observe map and map-to-base TF. Confirm grid origin, extent and configured base clearance.
2. Inspect the known-free path topic and status, distinguishing no frontier, stale map, absent localization and stalled movement.
3. A planned path says nothing about hardware authorization. Passive launch leaves physical output disabled. Hold permit, forward depth guard, ROS writer count and SDK execute/deadman/ready checks cover different gates.
4. For a stop or lost connection, treat physical state as unknown until confirmed independently. Preserve map and status evidence and return to passive monitoring.
