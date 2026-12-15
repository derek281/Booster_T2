# Physical operating cases

| Case | Inputs and expected result | Main gate or recovery |
| --- | --- | --- |
| 1. Connected, no project | Original robot producers only | Inventory native and ROS interfaces |
| 2. Dashboard only | Read-only telemetry and camera | Prove no command writers, or use passive CLI/RViz |
| 3. Stationary SLAM | RGB-D with CameraInfo and TF produces map and cloud | No motion permissions required |
| 4. Manual joystick with SLAM | Approved vendor control plus passive mapper | One commissioned owner and independent stop |
| 5. Perception | Verified camera; expected fixture detection | Compare encoding, model and inference ABI |
| 6. Dashboard, SLAM and perception | One source graph feeds three consumers | Check remaps, resource headroom and freshness |
| 7. Physical retargeting | Preview only at this stage | Verify model mapping without actuator replay |
| 8. Physical Sim-to-Real | SHADOW state comparison, no body command | Verify clock, joint order, direction, limits |
| 9. Navigation | Route preview over fresh grid and pose | Separate high-level command stage from planner |
| 10. Exploration | Frontier status/path on known free map | Verified pose and independently qualified hazard boundaries |
| 11. Full integrated physical | Stage each approved subsystem | Failures degrade readiness before affecting any command authority |
| 12. Robot disconnected | Stale telemetry and loss of authority | Reconnect in passive state and reauthorize separately |
| 13. Camera lost | Readiness and map age indicate fault | Observe source, QoS and clock before restarting consumers |
| 14. Localization lost | Plan invalid until fresh pose and route exist | Avoid presenting retained route as executable |
| 15. Perception unavailable | Optional feature degraded | Essential mapping independent unless profile explicitly depends on inference |
| 16. SDK lost | Software cannot confirm physical stop | Manufacturer-approved operator stop and safe-state verification |
| 17. Dashboard disconnected | UI unavailable | Any commissioned owner lease must expire independently of browser state |
| 18. Node crashes | Mark downstream data stale | Restart only affected passive application after safe isolation |
| 19. Robot reconnects | Passive telemetry only | New session and no implicit rearming |
| 20. Offline first startup | Verified staged artifacts and passive profile | No fallback to an incompatible architecture or firmware change |

For actual fault diagnosis see the [pre-deployment fault index](../physical_robot_troubleshooting/19_FAULT_INDEX_AND_DECISION_TREE.md).
