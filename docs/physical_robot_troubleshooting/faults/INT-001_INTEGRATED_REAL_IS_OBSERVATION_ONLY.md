# INT-001 Integrated REAL is observation-only

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Confirmed source behavior or verification gap |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py#L46) |
| Scope | WinDevPC WSL2 / isolated offline development graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Local reproduction or static review |
| Probability | Present in current source. Field frequency is unmeasured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

REAL opens mapping and telemetry but no motion executes. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Integrated bringup launches passive physical input, recorder and optional preview, separate from the SDK execution workflow.

Relevant current source near line 46:

```text
                                            ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])]))
    elif not sim and value("enable_slam") == "true":
        actions.append(include("booster_t2_slam", "physical_robot.launch.py", **args, use_sim_time="false"))
```

## 8.4 Failure mechanism

Integrated bringup launches passive physical input, recorder and optional preview, separate from the SDK execution workflow. Likely downstream symptom: rEAL opens mapping and telemetry but no motion executes. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

WinDevPC WSL2 / isolated offline development graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 launch booster_t2_bringup full_system.launch.py --show-args`.
2. Run `rg -n 'physical_robot|physical_frontier' Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py`. Read the exact line and its enclosing branch. A source match identifies code intent only; compare the installed launch or running graph next.

Healthy evidence for this fault: Integrated REAL creates no actuator publisher; implementation gap is tracked independently. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Treat both modes as observation and plan any separate staged execution launch with explicit approval and mock tests.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Retain the passive REAL default. Document an explicitly authorized, separate commissioning stage if adding a real playback facility. Any patch needs a reviewed SDK command contract and a mock boundary; enabling a hardware parameter by default would change the safety model.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a fresh local SIM profile or a saved fixture to isolate the regression. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Integrated REAL creates no actuator publisher; implementation gap is tracked independently. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [INT-002 Integrated profile is missing its authoritative input provider](INT-002_INTEGRATED_PROFILE_IS_MISSING_ITS_AUTHORITATIVE_INPUT_PROVIDER.md)
- [INT-003 Producer exits while panel stays online](INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md)
