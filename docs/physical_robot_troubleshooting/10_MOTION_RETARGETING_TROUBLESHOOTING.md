# Motion retargeting troubleshooting

The BVH node loads MuJoCo geometry, maps a clip into simulated joints and publishes visualization feedback. Audit source skeleton, units, transforms and model variant before evaluating the motion preview.

## Fault guides

- [RET-001 BVH input or MuJoCo asset is missing](faults/RET-001_BVH_INPUT_OR_MUJOCO_ASSET_IS_MISSING.md) (P1)
- [RET-002 Simulated axes or limits diverge from hardware](faults/RET-002_SIMULATED_AXES_OR_LIMITS_DIVERGE_FROM_HARDWARE.md) (P0)
- [SIM-001 Sim2Real files are visualization observations only](faults/SIM-001_SIM2REAL_FILES_ARE_VISUALIZATION_OBSERVATIONS_ONLY.md) (P0)
- [SIM-002 SHADOW watches receipt age rather than source age](faults/SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)
