# Dashboard architecture

The browser serves React/TypeScript from the FastAPI origin. REST fetches typed resources and guarded actions. The WebSocket sends identified telemetry and audit events. RobotScope and RobotRuntimeManager ensure that commands name their target and that the backend owns the corresponding adapter path.

```mermaid
flowchart LR
  UI["React pages and robot-scoped stores"] --> API["FastAPI REST and WebSocket"]
  API --> Adapter["Robot adapter and runtime health"]
  Adapter --> ROS["Existing ROS node and subscribers"]
  ROS --> Snapshot["Camera, sensor, exploration and OCR data"]
  API --> IPC["Simulator status, grid and guarded local socket"]
  IPC --> Sim["Gazebo scene and MuJoCo walker"]
```

| Profile | Data source | Command capability |
|---|---|---|
| Demonstration | Explicit mock feed | Mock commands only |
| Simulation | Real simulator IPC plus mock dashboard telemetry elsewhere | Local virtual walker only |
| Simulation with ROS | Simulator IPC and ROS cameras, joint samples, OCR and scan status | Local virtual walker only; ROS teleop is absent |
| ROS monitoring | ROS observations with fresh inputs required | Read-only with respect to motion; mapping and perception startup are separate software actions |
| Guarded ROS controls | External, independently configured ROS/SDK bridge | Existing audited command gates. Physical authorization depends on external bridge, robot state and capability acceptance |

Switch backend profile by stopping the current process and launching a new one. The robot selector still chooses an identity within that configured runtime. Motion guards and simulator request routing are separate. Switching profiles does not launch any SDK bridge.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
