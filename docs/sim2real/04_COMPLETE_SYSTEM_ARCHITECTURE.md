# System architecture

```mermaid
flowchart LR
    A["Gazebo or MuJoCo feedback"] --> B["Mode-scoped state adapter"]
    C["Verified physical ROS / DDS feedback"] --> B
    B --> D["Validated named state"]
    D --> E["Recorder and SHADOW comparison"]
    D --> F["Mock audit with no physical writer"]
    G["RGB-D SLAM → frontier"] --> H["Route and Twist preview"]
    H --> F
    H -. "future separately authorized handoff" .-> I["One command owner"]
    I --> J["Existing C++ SDK bridge"]
    J --> K["Vendor locomotion"]
```

Physical data and simulation can share a logical schema only after calibration. Keep transport domains and actuator paths separate. The diagram's dotted link is a design boundary, not a feature implemented by the proposed mock. The non-return of the recognition or mapping subsystem must invalidate motion authority independently of what the UI shows.
