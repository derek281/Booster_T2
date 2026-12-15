# Physical Validation Checklist

| Phase | Acceptance evidence |
|---|---|
| 1 Offline software | Validate parser, route, preview, stale TF, obstacle, cancellation, mock SDK failures and passive restart. |
| 2 Physical attachment | Confirm network, firmware/SDK, ROS/SDK domains and read-only permissions. |
| 3 Passive monitoring | Record valid images, calibration, stamps, TF and state at measured rates. |
| 4 Stationary SLAM | Inspect map frame, database selection, map QoS and CPU/memory headroom. |
| 5 Manual walking SLAM | Separately approved official operator workflow; record mapping drift and stop behavior. |
| 6 Planner-only | Confirm accepted path, no controller and no physical Twist publisher. |
| 7 Frontier preview | Verify free approach, clear route, status, and safe response to stale data. |
| 8 Official locomotion verification | Obtain vendor-confirmed interface limits, high-level stop semantics and safe communication-loss behavior. |
| 9 Supervised single goal | Only after the independent stop, authority, sensing, operator and environment prerequisites pass. |
| 10 Short exploration | Measure replanning, obstacle checks, coverage growth, failure handling and cancellation. |
| 11 Full sign-off | Evidence of completion or incomplete result, map persistence, restart behavior and documented residual limits. |

This audit reaches offline software evidence for selected behavior. Phases requiring the physical robot are pending. Physical autonomous operation is not established.

[Safety And Command Authorization](19_SAFETY_AND_COMMAND_AUTHORIZATION.md) · [Physical Robot Integration Guide](21_PHYSICAL_ROBOT_INTEGRATION_GUIDE.md) · [Missing Functionality Analysis](26_MISSING_FUNCTIONALITY_ANALYSIS.md) · [Development And Test Report](32_DEVELOPMENT_AND_TEST_REPORT.md)



[Start here](00_START_HERE.md)
