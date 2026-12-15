# Dashboard troubleshooting

Use CLI/RViz for the first command-free observation stage. Evaluate the dashboard separately with physical execution disabled. Local HTTP health, mock status, camera freshness and the robot SDK state answer different questions. The SIM browser frames are local graphical captures.

## Fault guides

- [DASH-001 ROS dashboard wrapper requests physical execution](faults/DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md) (P0)
- [DASH-002 Local dashboard port already bound](faults/DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md) (P2)
- [DASH-003 Mock UI badge mistaken for live telemetry](faults/DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md) (P1)
- [DASH-004 RViz stream has no fresh capture](faults/DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md) (P2)
- [INT-001 Integrated REAL is observation-only](faults/INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md) (P1)
- [INT-002 Integrated profile is missing its authoritative input provider](faults/INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md) (P1)
- [INT-003 Producer exits while panel stays online](faults/INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Readiness sequence

Use the browser and the local health endpoint to determine UI/backend reachability. Inspect mode and actual sample age. Independently observe the ROS camera and joint interfaces. For SIM diagnostics, inspect `/api/simulation/status` and the on-disk capture frame age; this feed does not originate from an attached physical camera. Evaluate the backend-only ROS entry point only after confirming the robot is disarmed and the command writers are accounted for. Keep the existing dashboard wrapper out of passive startup because of DASH-001.

**Observation boundary.** The backend-only script avoids starting a bridge process, while its normal ROS adapter still advertises command writers. For a command-free commissioning graph use a verified passive CLI/RViz profile. See [DASH-005](faults/DASH-005_BACKEND_ONLY_STILL_REGISTERS_COMMAND_PUBLISHERS.md).
