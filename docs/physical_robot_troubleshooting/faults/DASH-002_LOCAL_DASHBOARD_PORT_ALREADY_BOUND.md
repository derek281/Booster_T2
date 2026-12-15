# DASH-002 Local dashboard port already bound

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P2 |
| Evidence | Observed prior software incident |
| Source / package | [Booster_T2/dashboard/scripts/start_backend.sh](../../../Booster_T2/dashboard/scripts/start_backend.sh#L14) |
| Scope | WinDevPC WSL2 / isolated offline development graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Local reproduction or static review |
| Probability | Occurred in the cited local session. Recurrence depends on the same configuration. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Observed Errno 98 on 127.0.0.1:8000. User-supplied backend transcript reported Errno 98 on localhost port 8000. Current port ownership was not checked during this audit.

## 8.3 Root cause

Another process already owns the requested localhost socket.

Relevant current source near line 14:

```text
HOST="127.0.0.1"
PORT="${DASHBOARD_PORT:-8000}"

```

## 8.4 Failure mechanism

Another process already owns the requested localhost socket. Likely downstream symptom: observed Errno 98 on 127.0.0.1:8000. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

WinDevPC WSL2 / isolated offline development graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `ss -ltnp`. Identify owning process and interface. Do not stop unrelated listeners; compare ports to the verified local profile.
2. Run `curl -fsS http://127.0.0.1:8000/api/health`. Confirm the expected HTTP response and runtime mode. Unavailable service calls for checking the local listener and backend logs.

Healthy evidence for this fault: The correct health endpoint responds on the chosen local port. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Identify the existing backend. Reuse it if correct or select another unused local port through DASHBOARD_PORT.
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

The correct health endpoint responds on the chosen local port. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [DASH-001 ROS dashboard wrapper requests physical execution](DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md)
- [DASH-003 Mock UI badge mistaken for live telemetry](DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md)
- [DASH-004 RViz stream has no fresh capture](DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md)
