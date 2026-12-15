# DASH-003 Mock UI badge mistaken for live telemetry

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/dashboard/backend/app/main.py](../../../Booster_T2/dashboard/backend/app/main.py#L68) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Dashboard connected while camera and live sensor values are absent. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Mock status is not physical evidence; live camera data must come from the configured ROS graph.

Relevant current source near line 68:

```text
        services.logs.add(
            Severity.WARN if settings.mock_mode else Severity.INFO,
            "dashboard",
```

## 8.4 Failure mechanism

Mock status is not physical evidence; live camera data must come from the configured ROS graph. Likely downstream symptom: dashboard connected while camera and live sensor values are absent. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `curl -fsS http://127.0.0.1:8000/api/health`. Confirm the expected HTTP response and runtime mode. Unavailable service calls for checking the local listener and backend logs.
2. Run `ros2 topic list -t`. Check that the expected interface has the correct type in the current domain. Then inspect endpoints and samples before relying on it.

Healthy evidence for this fault: UI runtime mode and changing samples match actual passive ROS observations. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Use the backend-only ROS observer and compare a known sensor independently.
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

UI runtime mode and changing samples match actual passive ROS observations. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [DASH-001 ROS dashboard wrapper requests physical execution](DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md)
- [DASH-002 Local dashboard port already bound](DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md)
- [DASH-004 RViz stream has no fresh capture](DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md)
