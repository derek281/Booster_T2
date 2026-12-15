# Dashboard development progress

The baseline register contains 71 grouped features across 15 functional areas. Groups can represent several related controls. Worktree changes predating this repair were preserved.

| Work | State |
|---|---|
| Reconcile historical docs, source and observed baseline | Documented in initial register |
| Launcher default/port/profile correction | Implemented |
| ROS monitor source and simulator route scoping | Implemented |
| Physical frontier and simulated scan read-only cards | Implemented |
| ROS OCR and simulator joint observation | Implemented |
| BVH metadata and standalone preview instructions | Implemented |
| In-browser articulated model and motion preview | Open |
| Physical command and hardware acceptance | Open |
| Full browser interactions and ARM64 integration | Open |

Changed dashboard boundaries are scripts/start_backend.sh, scripts/start_dashboard.sh, backend settings, container, robot adapter/ROS manager, scope/simulation routes and frontend layout/pages/client. New modules include the observation bridge, manifest reader, read-only panels and focused backend tests. Existing simulator runner gained the optional isolated runtime directory.

Next development step: trace why the Gazebo retry stayed at the first map, starting with actual ROS RGB/depth delivery and TF in the simulator domain. Then replay recorded physical JointState, IMU, camera, calibration and TF in a localhost-only test graph, then run on-device passive observation acceptance. For GUI coverage, run the manual checklist or a browser harness and verify true disconnection, stale output and profile transitions before adding any physical controls.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
