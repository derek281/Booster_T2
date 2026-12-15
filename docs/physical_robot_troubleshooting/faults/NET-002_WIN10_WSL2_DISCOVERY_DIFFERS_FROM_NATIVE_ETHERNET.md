# NET-002 Win10 WSL2 discovery differs from native Ethernet

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md) · [Deployment checklist](../20_FINAL_DEPLOYMENT_CHECKLIST.md)

## 8.1 Fault identification

| Field | Finding |
| --- | --- |
| Severity | P1 |
| Evidence | Predicted integration or runtime fault |
| Source / package | [Booster_T2/tools/inspect_booster_t2_interfaces.sh](../../../Booster_T2/tools/inspect_booster_t2_interfaces.sh#L9) |
| Scope | Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. |
| Interfaces and nodes | See source anchor and detection command. No additional node, service or action is claimed. |
| Physical verification | Required |
| Probability | Conditional on the mismatch identified below. No hardware rate or probability was measured. |
| Safety impact | Blocks or degrades the affected verification stage. Preserve the current motion authorization state. |

## 8.2 Fault symptoms

Native observers see traffic while WSL2 does not. This describes a symptom to look for. No equivalent hardware incident was observed.

## 8.3 Root cause

WSL NAT and firewall boundaries can block DDS discovery. Mirrored networking is documented for eligible Windows 11 versions.

Relevant current source near line 9:

```text
ip route
if [[ -n "${CYCLONEDDS_URI:-}" ]]; then
    printf 'CycloneDDS configuration is set. Inspect its interface and peers locally.\n'
```

## 8.4 Failure mechanism

WSL NAT and firewall boundaries can block DDS discovery. Mirrored networking is documented for eligible Windows 11 versions. Likely downstream symptom: native observers see traffic while WSL2 does not. Downstream users should verify the data or command boundary directly before treating the next component as defective.

## 8.5 Diagnostic procedure

Approved target Jetson or native Linux passive observer. Use the same sourced ROS domain as the passive sensor graph. Commands below inspect state. On hardware run only within the read-only commissioning stage. Replace metavariables such as `DISCOVERED_JOY_TOPIC` with measured values.

Run `Get-NetAdapter` and `wsl --status` in Windows PowerShell. In the existing WSL terminal, run `ip -br address`. Compare with the native Linux passive observer.

Healthy evidence for this fault: Both intended observers see the same passive sources. If inspection shows missing output, first verify the process, prefix and expected provider. When the provider exists but the consumer sees no samples, check type, QoS and timestamp policy before modifying the launch.

## 8.6 Step-by-step repair

1. Preserve the output, active configuration, software versions and command ownership. For any motion-related fault follow the [approved stop and recovery order](../21_RECOVERY_AND_ROLLBACK_GUIDE.md).
2. Compare a native Ubuntu or onboard passive observer before changing middleware. Use a discovery design supported by the verified Windows version and approved firewall policy.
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

Both intended observers see the same passive sources. Repeat the diagnostic commands and archive actual results. A missing endpoint or incompatible data remains a failed check; no proposed result is recorded as a pass.

## 8.10 Rollback

Restore the saved configuration or select the previous versioned overlay and restart only its owning process. Preserve previous databases, model files and staged artifacts. If robot motion authority or firmware state is uncertain, keep the robot in its manufacturer-approved safe state and resume at passive verification.

## 8.11 Related faults

- [NET-001 Ethernet uses the wrong route or interface](NET-001_ETHERNET_USES_THE_WRONG_ROUTE_OR_INTERFACE.md)
