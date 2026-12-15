# Autonomous exploration

Reuse route and frontier planning. Separate path validity, current footprint, obstacle evidence and command ownership. Missing localization or map invalidates the active route. The physical depth gate does not qualify broader real-world hazard handling.

## Individual requirements

- [EXP-ADD-001 Reject malformed occupancy payloads](requirements/EXP-ADD-001_REJECT_MALFORMED_OCCUPANCY_PAYLOADS.md) (REQUIRED)
- [EXP-ADD-002 Reuse planner and existing route interfaces](requirements/EXP-ADD-002_REUSE_PLANNER_AND_EXISTING_ROUTE_INTERFACES.md) (PROVIDED BY EXTERNAL PACKAGE)
- [EXP-ADD-003 Separate hazard assurance from depth-window gate](requirements/EXP-ADD-003_SEPARATE_HAZARD_ASSURANCE_FROM_DEPTH_WINDOW_GATE.md) (PARTIALLY IMPLEMENTED)
- [EXP-ADD-004 Clear retained paths when validity is lost](requirements/EXP-ADD-004_CLEAR_RETAINED_PATHS_WHEN_VALIDITY_IS_LOST.md) (RECOMMENDED)
