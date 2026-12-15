# SIM-002 SHADOW watches receipt age rather than source age

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Confirmed source behavior or verification gap |
| Source / package | [Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py#L48) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | sim2real_motion_capture; configured JointState feedback and /sim2real/preview |
| Physical verification | Required |
| Probability | Present in current source. Field frequency is unmeasured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Delayed or replayed feedback can look fresh if it arrives recently. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Feedback validates a positive stamp and uses monotonic receipt time, without bounding source-header age.

Relevant current source near line 48:

```text
            return
        self.latest = (msg, time.monotonic())
        if self.recording is None:
```

## 8.4 Failure mechanism

Feedback validates a positive stamp and uses monotonic receipt time, without bounding source-header age. Likely downstream symptom: delayed or replayed feedback can look fresh if it arrives recently. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `timeout 8s ros2 topic echo --once DISCOVERED_JOINT_TOPIC --field header`. Expect a fresh sample or status. If nothing arrives, check the endpoint name, QoS and whether the owner is active.
2. Run `ros2 param get /sim2real_motion_capture use_sim_time`. Confirm the effective runtime value matches the selected mode. A missing parameter may mean the wrong node or overlay.

Healthy evidence for this fault: Fresh ordered samples still preview; delayed and future samples are rejected. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. On an isolated branch add a verified clock policy and upper age/future bounds. Exercise normal, stale and future fixtures while read-only.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

In `Capture.observe`, after validating the message shape and before storing it, propose this guard only for a verified shared-clock SHADOW/REAL profile:

```diff
+        if self.mode != "SIM":
+            age = self.get_clock().now().nanoseconds - stamp
+            if not 0 <= age <= 1_000_000_000:
+                return
         self.latest = (msg, time.monotonic())
```

The first line leaves SIM behavior alone. The next two compare source time with the observer's clock and exclude future or stale data before updating receipt freshness. The illustrative one-second bound needs qualification against the target clock and latency. Add a distinct diagnostic for rejected stamps, then run replay/future fixtures with no actuator bridge and rebuild `booster_t2_sim2real`.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

No additional package is inherent to this repair. If the audit finds a missing target component, stage the exact approved ARM64, Ubuntu and ROS/Python-compatible version and verify checksums before local installation. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Fresh ordered samples still preview; delayed and future samples are rejected. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [SIM-001 Sim2Real files are visualization observations only](SIM-001_SIM2REAL_FILES_ARE_VISUALIZATION_OBSERVATIONS_ONLY.md)
