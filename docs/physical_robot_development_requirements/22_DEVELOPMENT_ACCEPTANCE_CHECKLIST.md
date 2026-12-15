# Acceptance checklist

| Gate | Criterion | Evidence in this pass |
| --- | --- | --- |
| Documentation | Each registered requirement has its own guide and relative links resolve | Checked |
| Proposed patch context | Four review diffs apply cleanly to the current working tree in check-only mode | Checked; unapplied |
| Physical graph isolation | No command endpoints in the observation profile; SIM domain segregated | Proposed offline integration test |
| SDK verification | Actual T2 firmware, ABI and read-only SDK observations agree | Blocked on hardware |
| Physical input | Verified names/types/QoS, TF, optical calibration, clocks and ordered feedback | Blocked on hardware |
| Offline bundle | Completely reproducible, checksum-verified ARM64 install with rollback | Unverified target closure |
| Stationary SLAM | Synchronized RGB-D, valid TF, fresh map and cloud in the correct frame | Previously verified in simulation only |
| Retarget and Sim2Real | Named, stamped preview data only; no actuator subscriber | Existing preview path; physical sensor contract pending |
| Autonomous route | Fresh valid grid and pose, no retained active route on loss | Proposed regression tests |
| Physical motion | Approved ownership, manufacturer stop, fault and reconnect evidence | Not authorized or tested |

No hardware activity, installation, launch change or source patch was performed by this documentation pass.
