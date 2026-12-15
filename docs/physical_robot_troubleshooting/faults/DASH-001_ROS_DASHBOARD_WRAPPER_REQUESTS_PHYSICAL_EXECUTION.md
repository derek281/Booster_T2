# DASH-001 ROS dashboard wrapper requests physical execution

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P0 |
| Evidence | Confirmed source behavior or verification gap |
| Source / package | [Booster_T2/dashboard/scripts/start_dashboard.sh](../../../Booster_T2/dashboard/scripts/start_dashboard.sh#L202) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | booster_t2_teleop_node; /booster_t2/teleop/cmd_vel and deadman/execute gates |
| Physical verification | Required |
| Probability | Present in current source. Field frequency is unmeasured. |
| Safety impact | Keep physical movement disabled until this is resolved and independently validated. |

## 8.2 Fault symptoms

A monitoring startup can create a bridge configured for physical execution. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

The ROS wrapper passes both SDK and physical execution flags as true. Bridge gates apply later.

Relevant current source near line 202:

```text
            -p sdk_backend_enabled:=true \
            -p physical_execution_enabled:=true \
            -p sdk_domain_id:="${BOOSTER_SDK_DOMAIN:-0}" \
```

## 8.4 Failure mechanism

The ROS wrapper passes both SDK and physical execution flags as true. Bridge gates apply later. Likely downstream symptom: a monitoring startup can create a bridge configured for physical execution. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `rg -n 'sdk_backend_enabled|physical_execution_enabled' Booster_T2/dashboard/scripts/start_dashboard.sh`. Read the exact line and its enclosing branch. A source match identifies code intent only; compare the installed launch or running graph next.
2. Run `ros2 topic info -v /booster_t2/teleop/cmd_vel`. Compare publisher count, type, QoS and named node with the verified expected provider. Zero or conflicting owners require checking the producer and ROS domain.

Healthy evidence for this fault: Passive dashboard starts with no hardware-enabled motion bridge and no active permit. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. For passive inspection use the backend-only ROS launcher with the known sensor graph. Separate hardware bridge startup from dashboard startup.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

In `start_dashboard.sh` at its ROS teleop launch block, keep passive defaults:

```diff
-            -p sdk_backend_enabled:=true \
-            -p physical_execution_enabled:=true \
+            -p sdk_backend_enabled:=false \
+            -p physical_execution_enabled:=false \
```

These are independent opt-ins. The former avoids SDK backend setup and the latter prevents physical execution in this wrapper profile. Proposed validation is `bash -n`, followed by a mock-only launch inspecting flags and publishers. No colcon rebuild is needed for the shell script. A separate supervisor launch must own any authorized hardware operation.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Passive dashboard starts with no hardware-enabled motion bridge and no active permit. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [DASH-002 Local dashboard port already bound](DASH-002_LOCAL_DASHBOARD_PORT_ALREADY_BOUND.md)
- [DASH-003 Mock UI badge mistaken for live telemetry](DASH-003_MOCK_UI_BADGE_MISTAKEN_FOR_LIVE_TELEMETRY.md)
- [DASH-004 RViz stream has no fresh capture](DASH-004_RVIZ_STREAM_HAS_NO_FRESH_CAPTURE.md)
