# File and function connections

```mermaid
sequenceDiagram
    participant B as full_system.launch
    participant C as Capture
    participant J as JointState publisher
    participant F as motion_file
    participant V as Preview consumer
    B->>C: start capture(mode, joint_topic)
    J->>C: observe(msg)
    C->>F: finish -> save -> validate -> atomic replace
    C->>F: load -> JSON validation and order check
    C->>V: steady timer tick -> preview JointState
```

Launch resolves the setup.py console entry point to `capture.main`. The rclpy context creates Capture and spins the executor. `observe` receives DDS-delivered ROS JointState, `start/finish/load/cancel` receive Trigger requests, and `tick` is called by the steady timer. The other entry point creates `Scan`; its camera/joints callbacks feed its timer and start/cancel services. Simulation actuators are addressed through a Gazebo bridge for the simulated yaw topic. The C++ bridge is a different executable with a synchronous vendor dispatch boundary.
