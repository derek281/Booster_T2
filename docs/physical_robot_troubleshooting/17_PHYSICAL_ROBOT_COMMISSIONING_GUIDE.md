# Physical robot commissioning guide

**Current scope is passive preparation.** The onboard OS, SDK ABI, original sensors and safe physical behavior have not been verified. Use the manufacturer's T2 procedure and qualified on-site supervision for the robot, test space, protective equipment and stop controls. [Booster T2 safety and warnings](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

| Stage | Verification | Advance only when |
| --- | --- | --- |
| 0. Offline project | Check ARM64 Noble image, CPython tag, Kilted, SDK package, manifests and rollback snapshot | Matching staging build and passive tests meet the deployment checklist |
| 1. Physical connection | Identify the robot and firmware, approved Ethernet interface and existing addresses with motion disabled | Hardware/network owner has verified the site configuration |
| 2. DDS and ROS | Compare native read-only SDK discovery with the ROS graph, record devices, domains, middleware and types | Independent passive communication is demonstrated |
| 3. Passive sensors | Inspect RGB, depth, CameraInfo, IMU, joint states, battery, odom and TF for publisher identity, encoding, frames, timing and rates | Actual hardware inputs are identified and calibrated |
| 4. Dashboard | Establish command-free observation with CLI/RViz, then compare the dashboard separately with hardware execution disabled | Mock mode is excluded and dashboard command writers and bridge state are explicitly accounted for |
| 5. Stationary SLAM | Check timestamped camera/odom TF, fresh database filename and nonempty grid/cloud while stationary | The local map is repeatable against fixed features |
| 6. Perception | Run controlled positive and negative fixture sets using approved inference models | Target wheel/model/backend and measured accuracy meet the intended observation use |
| 7. Integrated passive | Run selected monitoring, SLAM and perception together and inspect latency/freshness | Shared resources and input contracts stay within measured limits |
| 8. SDK verification | Correlate vendor firmware and SDK package, capabilities, return codes and stop requirements | Vendor supported state and abort procedure are agreed and independently checked |
| 9. Manual movement | Separate, explicitly approved manufacturer-supervised test plan with one command owner | Stop, release, disconnect and restart behavior has physical evidence |
| 10. Retarget / Sim2Real | Shadow comparison of names, orders, signs, ranges, timestamps and observation-only playback | Physical motion compatibility is formally qualified before any future execution proposal |
| 11. Navigation | Inspect route preview, pose, footprint and map boundary without actuating | Reachability and unobserved terrain limitations are understood |
| 12. Exploration | Separate site risk review, owner arbitration and approved obstacle/hazard validation | Independent safety evidence and explicit operator approval exist |
| 13. Integrated operation | Stage handoff, stop responsibility, logs, versions and rollback | All relevant gates have signed verification results |

Record actual pass/fail evidence for every step. A soft application stop or command timeout is a software signal and must be assessed separately from vendor-approved physical stop behavior. The scope of the current depth profile is single-level visible terrain. Keep motion and autonomous trials blocked until the relevant physical checklist gates pass. [Booster T2 overview](https://docs.booster.tech/docs/product-manual/t2/getting-started/overview/)

[Final checklist](20_FINAL_DEPLOYMENT_CHECKLIST.md) · [Recovery and rollback](21_RECOVERY_AND_ROLLBACK_GUIDE.md)

**Observation boundary.** The backend-only script avoids starting a bridge process, while its normal ROS adapter still advertises command writers. For a command-free commissioning graph use a verified passive CLI/RViz profile. See [DASH-005](faults/DASH-005_BACKEND_ONLY_STILL_REGISTERS_COMMAND_PUBLISHERS.md).
