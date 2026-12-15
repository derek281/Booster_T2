# Implementation progress

| Area | Current state |
| --- | --- |
| Audit and discovery | Source audit, read-only discovery and RGB-D diagnostics implemented |
| Native adapter | Direct ROS subscription/remapping and diagnostics integrated. New typed native motor and odometer ROS conversion awaits verified mapping and hardware evidence |
| Sim2Real | Simulation observation recording, file validation, visual preview and SHADOW joint layout/freshness checks implemented |
| Supported physical motion | Existing high-level SDK execution paths retained. Recorded motion execution, full compatibility checks and hardware feedback validation are pending |
| Scan | Simulated stationary head scan implemented. Physical actuation, cloud/image archives and recorded scan reports pending |
| Perception and SLAM | Gazebo/physical RGB-D inputs, RTAB-Map and optional existing inference integrated. Full inference and recorded-data test matrix pending |
| Exploration | Existing frontier preview and virtual exploration reused. Integrated mission orchestration, map coverage/reporting and global source arbitration pending |
| Hardware | No physical robot available. Physical deployment is unverified |

See [the offline test report](TEST_REPORT.md) for the successful Gazebo run and remaining validation.
