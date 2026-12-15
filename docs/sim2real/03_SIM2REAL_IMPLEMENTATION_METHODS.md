# Implementation methods

| Method | Input → output | What must transfer | T2 recommendation |
| --- | --- | --- | --- |
| High-level locomotion | body-frame velocity → vendor walking request | frame, sign, units, limits, authorization | Preferred progression after passive and mock validation |
| Trajectory adaptation | joint or Cartesian sequence → approved motion interface | calibrated order, limits, initial state, stability, timing | Use BVH and recorded JSON for preview unless the exact vendor interface is verified |
| Policy transfer | ordered observations → numerical action | model version, scales, action meaning, latency, contacts | Keep the current policy in MuJoCo; do not connect its targets to physical motors |
| State adaptation | DDS / ROS feedback → normalized observation | types, units, timestamps, frame authority, firmware | Required for read-only deployment |
| Hybrid | sensing and intent → gated vendor execution | all boundary contracts plus unique ownership | Overall architecture selected here |

Direct joint control would cross the physical actuator boundary and is outside this proposal. See [SDK interface](09_BOOSTER_SDK_INTERFACE_GUIDE.md).
