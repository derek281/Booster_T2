# Sim2Real troubleshooting

SIM records observed joints. SHADOW verifies joint order and receipt freshness and can compare visualization values. Recorded observed states lack a verified manufacturer actuator contract.

## Fault guides

- [SIM-001 Sim2Real files are visualization observations only](faults/SIM-001_SIM2REAL_FILES_ARE_VISUALIZATION_OBSERVATIONS_ONLY.md) (P0)
- [SIM-002 SHADOW watches receipt age rather than source age](faults/SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md) (P1)
- [RET-001 BVH input or MuJoCo asset is missing](faults/RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md) (P1)
- [RET-002 Simulated axes or limits diverge from hardware](faults/RET-002_SIMULATED_AXES_OR_LIMITS_DIVERGE_FROM_HARDWARE.md) (P0)
- [INT-001 Integrated REAL is observation-only](faults/INT-001_INTEGRATED_REAL_IS_OBSERVATION_ONLY.md) (P1)
- [INT-002 Integrated profile is missing its authoritative input provider](faults/INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md) (P1)
- [INT-003 Producer exits while panel stays online](faults/INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Mode and file interpretation

SIM can record calibrated simulator observations into versioned JSON. SHADOW can compare the file with incoming named joint observations; REAL here still uses the read-only capture/preview node. Verify robot identity and joint order, then determine whether source time, signs and units are supported. Require checks for position/velocity/acceleration limits, observed start pose, synchronized timing and manufacturer-supported operation before creating any future validated command artifact. All fixtures in the audit are proposed and prohibit physical transmission.
