# Recovery and rollback guide

## Unexpected motion or loss of control

Use the manufacturer-approved stop procedure and on-site operator instructions. Preserve physical isolation until the robot state is independently known. A dashboard indication or DDS zero command cannot establish a physical stop when the transport or application has failed. Do not restart or change operating mode to clear a fault until the operator confirms the robot is in an approved safe state. [Booster T2 safety and warnings](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

## Stop, restore, verify

1. Preserve observed status, time, firmware and SDK versions, active topic endpoints, software versions and operator context. Retain the original logs and database.
2. After the operator secures the robot, remove authorization through the approved control path. Stop only the specific owning application or launch from its terminal. Avoid broad process termination, automatic rearm and process restarts during an unsafe state.
3. Restore in dependency order: network and DDS, passive native telemetry, calibrated camera and TF, passive mapping, UI and perception, and finally approved preview. Revalidate each boundary before enabling the next component.
4. Restore a previously reviewed versioned overlay by sourcing its documented prefix from a clean shell. Restore only saved configuration files relevant to the change. Rebuild into a separate install if the ABI or interface changed.
5. Resume at passive verification. A movement or autonomy trial requires a new authorization and success at every previous physical gate.

| Failure | Recovery and rollback |
| --- | --- |
| App or ROS node exits | Preserve its log and dependent symptoms. Restart only the failed read-only application after resolving cause and checking source/prefix. Compare rates and message freshness after restart. |
| SDK/DDS disconnected | Keep motion disabled. Restore the verified interface and discovery profile, then use read-only probes under site authorization. |
| Camera missing | Verify power, stream format, TF and capture ownership. Roll back to the last calibrated sensor profile. |
| SLAM database corruption or bad path | Preserve the original. Use SQLite read-only on a copy if installed, restore a known compatible backup or use a fresh mapping database path. |
| Inference model failure | Disable optional model loading in the passive staging profile. Restore audited weights and interpreter from the checksum manifest and test a saved fixture. |
| Dashboard unavailable | Identify port ownership and restart only the local passive backend. Check API mode plus real image delivery separately. |
| Navigation has no path | Cancel the mission through its approved interface and inspect passive grid, pose, clearance and route preview. |
| Dependency install or upgrade fails | Preserve the apt/pip logs. Restore the approved application environment or image from staging. Do not downgrade the firmware or JetPack by hand. |
| Incorrect configuration | Restore the exact saved YAML, launch override or environment of the affected profile. If ownership, motion limit or calibration changed, go back to the earlier commissioning stage. |
| Unexpected physical behavior | Use vendor stop and record the event. Escalate to qualified site personnel and vendor support before restoring motion authorization. |

[Commissioning stages](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md) · [Deployment checklist](20_FINAL_DEPLOYMENT_CHECKLIST.md)
