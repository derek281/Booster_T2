# Robot safety troubleshooting

Application zero commands, deadman and watchdog provide software behaviors. Commission the manufacturer-approved stop, site supervision and independent physical state confirmation before any motion.

## Fault guides

- [SAFE-001 Publisher count is not global command arbitration](faults/SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md) (P0)
- [SAFE-002 SDK communication loss prevents confirming software stop](faults/SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md) (P0)
- [SAFE-003 Restart or reconnect retains unexpected motion authority](faults/SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md) (P0)
- [DASH-001 ROS dashboard wrapper requests physical execution](faults/DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md) (P0)
- [DASH-002 Local dashboard port already bound](faults/DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md) (P2)
- [DASH-003 Mock UI badge mistaken for live telemetry](faults/DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md) (P1)
- [DASH-004 RViz stream has no fresh capture](faults/DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md) (P2)
- [EXP-001 Forward depth gate cannot verify falls or blind spots](faults/EXP-001_FORWARD_DEPTH_GATE_CANNOT_VERIFY_FALLS_OR_BLIND_SPOTS.md) (P0)
- [EXP-002 No reachable frontier or stale occupancy](faults/EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md) (P1)
- [EXP-003 Stalled exploration stays halted](faults/EXP-003_STALLED_EXPLORATION_STAYS_HALTED.md) (P2)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

[Booster T2 safety and warnings](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

## Motion commissioning blockers

The ROS dashboard wrapper, source freshness gap in SHADOW, preview-only motion files, partial depth coverage and topic-level command ownership checks require separate treatment. In passive mode do not start programs that automatically enter an execution-enabled profile. At the vendor stop boundary the operator must verify actual robot state and site requirements independently of dashboard or DDS feedback. Keep a human supervisor and manufacturer-approved safe stop process whenever a later run is separately authorized.
