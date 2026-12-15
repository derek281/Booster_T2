# Missing functionality and readiness

| Gap | Current evidence | Next verification |
| --- | --- | --- |
| Native normalized state | Capture only receives configured ROS JointState | Verify actual T2 sources and implement calibrated read-only adapter where required |
| Clocks and authorization | Current capture uses receipt freshness, teleop has separate latches | Evaluate source age and mock timeout/reconnect responses |
| Real motion playback | JSON stores observed states and marks hardware execution unsupported | Identify manufacturer-supported capability and approval contract |
| Calibration/limits | Same-name comparisons cannot establish physical axes or limits | Qualified robot revision, axes and constraints |
| Policy contract | Upstream simulation controller handles inference | Recover exact checkpoint and observation/action semantics before any proposal to transfer |
| Safety authority | DDS topic ownership checks cover only one graph boundary | Site-approved independent stop and explicit command-owner design |
| Deployment | Target unavailable | ARM64 SDK/Python/ROS artifact closure and measured firmware behavior |

The current system is **partially implemented**. Physical interface, SDK compatibility and safe behavior require evidence. The offline mock verifies only a proposed boundary.
