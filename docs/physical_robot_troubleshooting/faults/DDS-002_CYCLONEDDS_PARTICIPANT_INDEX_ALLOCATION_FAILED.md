# DDS-002 CycloneDDS participant index allocation failed

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Observed prior software incident |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py#L41) |
| Scope | WinDevPC WSL2 / isolated offline development graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Local reproduction or static review |
| Probability | Occurred in the cited local session. Recurrence depends on the same configuration. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Observed Failed to find a free participant index on test domain 178. Saved local log /tmp/t2-rviz-regression.NQw68l/launch.log, lines 28–48. No new reproduction was attempted.

## 8.3 Root cause

Participant allocation failed. Logs do not establish whether the cause was port ownership, configuration or another allocation constraint.

Relevant current source near line 41:

```text

def reserve_simulation(context, resources, rgb_topic):
    domain = int(context.environment.get("ROS_DOMAIN_ID") or "0")
```

## 8.4 Failure mechanism

Participant allocation failed. Logs do not establish whether the cause was port ownership, configuration or another allocation constraint. Likely downstream symptom: observed Failed to find a free participant index on test domain 178. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

WinDevPC WSL2 / isolated offline development graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ss -lunp`. Identify owning process and interface. Do not stop unrelated listeners; compare ports to the verified local profile.
2. Run `printenv CYCLONEDDS_URI ROS_DOMAIN_ID ROS_AUTOMATIC_DISCOVERY_RANGE`. Compare each printed setting with the site-approved configuration. Unset values may use middleware, SDK or launch defaults.

Healthy evidence for this fault: All expected nodes join without a participant allocation error. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Identify the owning processes and scoped DDS settings. Stop only the affected launch and retry in an approved isolated SIM domain.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Start with the configuration, dependency or commissioning correction above. A source patch needs evidence from the recorded failing case; the current diagnostic alone does not justify a speculative code change.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a fresh local SIM profile or a saved fixture to isolate the regression. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

All expected nodes join without a participant allocation error. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [DDS-001 ROS and native SDK discovery settings disagree](DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md)
