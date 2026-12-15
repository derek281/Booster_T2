# Current and required architecture

```mermaid
flowchart LR
  H["Verified T2 ROS / vendor DDS"] --> I["Passive input and readiness"]
  S["Isolated Gazebo / MuJoCo"] --> C["SIM capture and preview"]
  I --> M["RTAB-Map and camera TF"]
  I --> D["Command-free observation"]
  M --> V["Map visualization"]
  M --> F["Frontier / Nav2 route preview"]
  F -. "qualified intent only" .-> G["Future sole command owner"]
  O["Commissioned manual owner"] -. "qualified handoff" .-> G
  G -. "explicit authorization" .-> B["Existing C++ Booster SDK bridge"]
  B --> R["Vendor locomotion"]
```

Solid paths show existing capability or the required passive provider relationship. The command-free dashboard requires the planned adapter changes. Dotted boundaries are conditional deployment work. Independent manufacturer-approved stop and manual override remain outside an autonomy timeout. No new locomotion or SLAM stack is proposed.

The current project has separate ROS bridge, SLAM, perception, retarget, Sim2Real, native monitor and bringup packages plus two interface packages. The dashboard lives outside the ROS workspace and can create ROS command endpoints despite its passive-looking UI. See the [gap register](01_COMPLETE_PROJECT_GAP_ANALYSIS.md) and [proposed changes](23_PROPOSED_CODE_AND_PATCHES.md).
