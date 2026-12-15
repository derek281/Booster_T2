# Sim-to-Real failure triage

- **Expected fresh data but no preview:** confirm recording file schema and current joint-topic publisher. Verify `preview_file`, then compare header age and names. The existing capture timeout uses wall receive time; its source-header gap is recorded in [SIM-002](../../physical_robot_troubleshooting/faults/SIM-002_SHADOW_WATCHES_RECEIPT_AGE_RATHER_THAN_SOURCE_AGE.md).
- **Correct motion in simulator, wrong physical axes:** preserve the preview, stop escalation and check target revision, order, radians vs degrees, zero pose and direction using a calibrated no-motion procedure. See [retargeting integration](../16_MOTION_RETARGETING_INTEGRATION.md).
- **Planner emits path with no physical movement:** verify mode and path validity first. The integrated REAL profile is passive. Never arm motion merely to silence diagnostic errors.
- **Operator loses control or connection:** use the manufacturer's site-approved stop procedure and independently verify physical state. Restore only passive monitoring until the full gate is reviewed. See [physical recovery](../../physical_robot_troubleshooting/21_RECOVERY_AND_ROLLBACK_GUIDE.md).
- **Backend exists but SDK action fails:** identify the actual SDK/RMW, vendor status and wrapper logs. Preserve gates and verify the independent native and ROS domains.
