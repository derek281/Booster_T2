# Network and DDS troubleshooting

Compare physical link, addressing, routing and then ROS/native discovery. The SDK and ROS domain variables are independent inputs. A native observer is the control case for Windows 10 WSL2. Do not infer Windows host version from uname.

## Fault guides

- [NET-001 Ethernet uses the wrong route or interface](faults/NET-001_ETHERNET_USES_THE_WRONG_ROUTE_OR_INTERFACE.md) (P1)
- [NET-002 Win10 WSL2 discovery differs from native Ethernet](faults/NET-002_WIN10_WSL2_DISCOVERY_DIFFERS_FROM_NATIVE_ETHERNET.md) (P1)
- [DDS-001 ROS and native SDK discovery settings disagree](faults/DDS-001_ROS_AND_NATIVE_SDK_DISCOVERY_SETTINGS_DISAGREE.md) (P1)
- [DDS-002 CycloneDDS participant index allocation failed](faults/DDS-002_CYCLONEDDS_PARTICIPANT_INDEX_ALLOCATION_FAILED.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

[Microsoft WSL networking requirements](https://learn.microsoft.com/windows/wsl/networking)

## Layer-by-layer isolation

Record expected data endpoints and control channels before connecting. Confirm link and route with `ip -br link` and `ip route get ROBOT_IP`. Compare Windows PowerShell and WSL observations separately. Next inspect current middleware and discovery configuration without editing firewall rules. Then inspect compatible ROS readers and writers, followed by the native SDK's passive observer at an approved stage. DDS participant creation failures can occur before any robot traffic. Matching ROS discovery does not confirm native SDK RPC or feedback.
