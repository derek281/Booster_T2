# SAFE-001 Publisher count is not global command arbitration

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Confirmed source behavior or verification gap |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py#L143) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | physical_frontier, booster_t2_teleop_node; /booster_t2/teleop/cmd_vel |
| Physical verification | Required |
| Probability | Present in current source. Field frequency is unmeasured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

Multiple control paths may remain even if one ROS writer is counted. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

One ROS topic discovery check does not cover vendor input, other domains or graph races.

Relevant current source near line 143:

```text
            return
        competing = self.count_publishers(SDK_VELOCITY) != 1
        if allowed and not competing:
```

## 8.4 Failure mechanism

One ROS topic discovery check does not cover vendor input, other domains or graph races. Likely downstream symptom: multiple control paths may remain even if one ROS writer is counted. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 topic info -v /booster_t2/teleop/cmd_vel`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.
2. Run `ros2 topic info -v /booster_t2/teleop/deadman`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.

Healthy evidence for this fault: One audited owner and deterministic deauthorization are demonstrated prior to physical commissioning. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Keep actuator disabled until ownership covers every command source. Put a proposed sole gateway behind mocked multi-source and loss tests.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Propose a command-owner design before changing source. Route manual and autonomous requests through named input channels to one gateway that alone owns the SDK command endpoint; expire ownership on transfer, loss or mode change; make reauthorization explicit. Keeping the existing publisher count as a diagnostic is useful, but the gateway still requires the documented vendor scope. No safe one-line patch implements this boundary. Review with a mock SDK and injected race, crash and reconnect cases before proposing a target branch.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

One audited owner and deterministic deauthorization are demonstrated prior to physical commissioning. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [SAFE-002 SDK communication loss prevents confirming software stop](SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md)
- [SAFE-003 Restart or reconnect retains unexpected motion authority](SAFE-003_RESTART_OR_RECONNECT_RETAINS_UNEXPECTED_MOTION_AUTHORITY.md)
