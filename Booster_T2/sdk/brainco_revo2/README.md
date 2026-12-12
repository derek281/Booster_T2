# BrainCo Revo2 SDK and offline packages

This directory stages the upstream sources and offline dependencies supplied
in [Booster_T2/revo2_setup/01_online](../../revo2_setup/01_online). The original staging folder is the source for
restoring the local files. The project tracks the package lists and source
revisions. Downloaded archives and source snapshots are kept local.

| Directory | Contents |
|---|---|
| `source/brainco-hand-sdk` | BrainCo Stark SDK source release and examples |
| `source/brainco_hand_ros2` | ROS 2 driver, simulation, and MoveIt packages |
| `source/revo2_description` | Revo2 URDF, meshes, and visualization |
| `source/brainco-description` | BrainCo model and simulation assets |
| `source/unitree-g1-brainco-hand` | Upstream Unitree G1 integration for reference |
| `wheels/amd64_py312`, `wheels/arm64_py312` | Python 3.12 wheel sets for both architectures |
| `debs/amd64`, `debs/arm64` | Ubuntu 24.04 and ROS 2 Kilted packages by architecture |

`source-revisions.txt` records the exact snapshots. The Debian package
selection follows `apt_requirements.txt` and its required dependencies.
`requirements.txt` pins the offline Python requirements, including Stark SDK
2.0.9. The Revo ROS 2 repository documents Humble as its development target.
The Kilted dependency bundle prepares a Kilted environment. Source
compatibility and hardware operation require separate validation.
