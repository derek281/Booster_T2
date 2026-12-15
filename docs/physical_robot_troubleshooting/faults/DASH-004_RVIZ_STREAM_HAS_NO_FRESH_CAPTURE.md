# DASH-004 RViz stream has no fresh capture

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P2 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/dashboard/backend/app/api/simulation.py](../../../Booster_T2/dashboard/backend/app/api/simulation.py#L22) |
| Scope | WinDevPC WSL2 / isolated offline development graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Local reproduction or static review |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Browser pane blank while native RViz map exists. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Preview depends on JPEG capture and file freshness, separate from ROS cloud delivery.

Relevant current source near line 22:

```text
FRAME_DIR = Path(__file__).resolve().parents[5] / ".booster-runtime" / "dashboard-simulation"
FRAME_TIMEOUT = 3.0
router = APIRouter(prefix="/simulation", tags=["simulation"])
```

## 8.4 Failure mechanism

Preview depends on JPEG capture and file freshness, separate from ROS cloud delivery. Likely downstream symptom: browser pane blank while native RViz map exists. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

WinDevPC WSL2 / isolated offline development graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `curl -fsS http://127.0.0.1:8000/api/simulation/status`. Confirm the expected HTTP response and runtime mode. Unavailable service calls for checking the local listener and backend logs.
2. Run `stat .booster-runtime/dashboard-simulation/rviz.jpg`. Verify that the file or directory exists, has the intended metadata and is the correct file type. If absent follow the asset or overlay evidence.
3. Run `printenv DISPLAY`. Compare each printed setting with the site-approved configuration. Unset values may use middleware, SDK or launch defaults.

Healthy evidence for this fault: JPEG file updates and corresponding pane is live. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Use the supported local graphical capture for the correct SIM or physical view. Verify native RViz first.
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

JPEG file updates and corresponding pane is live. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [DASH-001 ROS dashboard wrapper requests physical execution](DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md)
- [DASH-002 Local dashboard port already bound](DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md)
- [DASH-003 Mock UI badge mistaken for live telemetry](DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md)
