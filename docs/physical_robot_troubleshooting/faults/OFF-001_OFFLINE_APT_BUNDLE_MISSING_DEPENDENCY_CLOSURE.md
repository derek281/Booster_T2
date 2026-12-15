# OFF-001 Offline apt bundle missing dependency closure

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/docs/physical_t2_offline.md](../../../Booster_T2/docs/physical_t2_offline.md#L13) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Offline APT cannot resolve dependencies. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

Top-level debs alone do not guarantee versioned transitive packages for ARM64 Noble.

Relevant current source near line 13:

```text

## 1. Identify the offline target and package folders

```

## 8.4 Failure mechanism

Top-level debs alone do not guarantee versioned transitive packages for ARM64 Noble. Likely downstream symptom: offline APT cannot resolve dependencies. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

1. Run `dpkg-deb -f /path/to/package.deb Package Version Architecture Depends`.
2. Run `apt-cache policy ros-kilted-rtabmap-slam`. Verify approved versions are known in the offline mirror or cache. A missing or wrong-architecture candidate stops installation planning.

Healthy evidence for this fault: Local simulation resolves all packages with zero remote fetch. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Resolve and test the complete package set on matching ARM64 staging. Transfer checksums and simulate without downloads before installing.
3. Apply changes only after review and in the selected staging environment. Recheck with the diagnostics above before starting the next stage.

Start with the configuration, dependency or commissioning correction above. A source patch needs evidence from the recorded failing case; the current diagnostic alone does not justify a speculative code change.

## 8.7 Alternative methods

| Method | Tradeoff and offline compatibility | Safety effect |
| --- | --- | --- |
| Correct the identified boundary in staging | Preserves the intended integration profile; uses verified artifacts | Requires confirmation before promotion |
| Use a known-good isolated passive observer or replay to localize the failure before replacing components. | Reduces diagnostic scope; a replay cannot prove hardware behavior | Keeps the test read-only |

## 8.8 Offline repair

Use a complete ARM64 Noble deb snapshot including declared dependency closure. Simulate `apt-get -s --no-download install /absolute/path/to/bundle/*.deb` before any approved installation. Version pins depend on the verified Jetson image. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Local simulation resolves all packages with zero remote fetch. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [OFF-002 Offline models or calibration files omitted](OFF-002_OFFLINE_MODELS_OR_CALIBRATION_FILES_OMITTED.md)
