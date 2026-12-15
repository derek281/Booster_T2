# Environment and dependency guide

Verified development environment is Ubuntu 24.04.5 LTS, AMD64, Python 3.12.3, with a Microsoft WSL2 kernel. The robot computer is uninspected. Match the approved Jetson release, architecture and native loader before promoting artifacts.

## Fault guides

- [ENV-001 Wrong CPU or OS target](faults/ENV-001_WRONG_CPU_OR_OS_TARGET.md) (P1)
- [ENV-002 Python extension or wheel ABI mismatch](faults/ENV-002_PYTHON_EXTENSION_OR_WHEEL_ABI_MISMATCH.md) (P1)
- [BLD-001 Sourced overlay selects stale package](faults/BLD-001_SOURCED_OVERLAY_SELECTS_STALE_PACKAGE.md) (P1)
- [BLD-002 SDK archive or loader dependency mismatch](faults/BLD-002_SDK_ARCHIVE_OR_LOADER_DEPENDENCY_MISMATCH.md) (P1)

## Package-level recommendations

- Confirmed findings and predicted faults are separated by evidence in the linked guides.
- For a profile or dependency change, retain the previous approved overlay and first test the selected subsystem alone.
- Record missing producer, transport, type, frame, freshness, dependency and stop evidence before advancing commissioning.
- Run any proposed source patch only in an isolated branch and use a mock or passive fixture first. The audit changes documentation alone.

[Complete fault report](01_COMPLETE_PROJECT_FAULT_REPORT.md) · [Commissioning](17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md)

## Development and target baseline

| Layer | Local evidence | Target admission |
| --- | --- | --- |
| Ubuntu / CPU | Ubuntu 24.04.5 LTS and amd64 | Verify Jetson OS and aarch64 locally before copying debs |
| Python | Python 3.12.3 from /usr/bin/python3 | Match interpreter and CPython ABI for ROS extensions and inference wheels |
| ROS | Installed Kilted RTAB-Map wrapper packages at 0.23.13 and core package at 0.23.14 | Capture exact target builds and resolved underlay/overlay |
| GUI / simulator | WSL2 development path with extracted Gazebo runtime in the workstation checkout | Treat GUI, Gazebo and MuJoCo as optional target workloads, separate from passive mapping |
| Native libraries | CMake selects x86_64 or aarch64 SDK static archive | Confirm target loader dependencies and SDK ABI before probing |
| ML | Local package names and configured CUDA device do not identify JetPack ABI | Inspect NVIDIA release and current wheel metadata before installation |
