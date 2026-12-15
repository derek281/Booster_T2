# BLD-001 Sourced overlay selects stale package

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py#L16) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Old arguments or a previously fixed launch failure reappear. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Package prefix may select an earlier copied install instead of current source.

Relevant current source near line 16:

```text

def default_database_path():
    directory = Path(os.environ.get("ROS_HOME") or (Path.home() / ".ros")).expanduser()
```

## 8.4 Failure mechanism

Package prefix may select an earlier copied install instead of current source. Likely downstream symptom: old arguments or a previously fixed launch failure reappear. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ros2 pkg prefix booster_t2_slam`. Confirm the returned path is the approved workspace install or system underlay. Resolve duplicate/stale prefixes before restarting.
2. Run `ros2 pkg prefix booster_t2_bringup`. Confirm the returned path is the approved workspace install or system underlay. Resolve duplicate/stale prefixes before restarting.
3. Run `printenv AMENT_PREFIX_PATH`. Compare each printed setting with the site-approved configuration. Unset values may use middleware, SDK or launch defaults.

Healthy evidence for this fault: Installed launch files match the approved commit and source snapshot. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Source Kilted and only the approved overlay from a clean shell. Rebuild changed packages into a versioned install.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Start with the configuration, dependency or commissioning correction above. A source patch needs evidence from the recorded failing case; the current diagnostic alone does not justify a speculative code change.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Installed launch files match the approved commit and source snapshot. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [BLD-002 SDK archive or loader dependency mismatch](BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md)
