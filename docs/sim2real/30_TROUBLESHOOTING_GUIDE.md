# Troubleshooting

| Symptom | First check | Next action |
| --- | --- | --- |
| No motion recording | Mode SIM, exact joint_topic and source stamp >0 | Verify the selected simulator domain and actual publisher |
| Name-order comparison rejected | Inspect recording names and incoming ROS JointState | Validate the robot variant and authorized mapping; do not compare by index alone |
| Preview stops after incoming data stops | Receipt and source age, device/ROS clock | Verify timestamps and replay integrity |
| No RTAB-Map map | RGB-D/CameraInfo, frame transforms, database path | Inspect input diagnostics and the installed launch overlay |
| Model fails to load | Policy asset and MuJoCo ABI, separately verify model joint order | Reproduce in an isolated matching environment |
| Command refused or unexpected motion authority | Separate projection/preview, ROS writer and SDK state evidence | Keep hardware disabled and follow site stop and recovery procedure |

See [dedicated fault cases](faults/01_SIM2REAL_FAILURE_TRIAGE.md) and [full physical fault index](../physical_robot_troubleshooting/19_FAULT_INDEX_AND_DECISION_TREE.md).
