# Safety and command authorization

| State | Physical forwarding | Required response |
| --- | --- | --- |
| Disconnected/start/reconnect | No | Invalidate earlier grants, clear pending commands, confirm ownership and state |
| Passive observation | No | Verify source clocks, frames, ownership and manufacturer mode |
| Mock validated | No | Preserve offline evidence and investigate discrepancies |
| Waiting for authorization | No | Require independent site authorization and validated stop path |
| Separately authorized supervised operation | Only under manufacturer/site-approved conditions | Bound limits, detect stale data, enforce source ownership and retain manual override |
| Fault / release / loss | Revoke through approved path | Stop has priority; independently confirm actual physical state before resuming |

The current bridge's velocity watchdog and latched execute/deadman flags are independent. A discovered writer-count check does not cover other vendor channels, transport loss or races. A synchronous vendor call can affect callback scheduling. See [fault register](../physical_robot_troubleshooting/01_COMPLETE_PROJECT_FAULT_REPORT.md). The backend-only dashboard does not start a motion bridge but may still register command publishers. Use approved command-free CLI/RViz for first physical observation. Application-level guards are not a vendor stop or an independent interlock. [Booster T2 safety and warnings](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)
