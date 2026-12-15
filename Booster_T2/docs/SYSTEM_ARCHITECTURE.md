# Integrated architecture

```mermaid
flowchart LR
    Gazebo["SIM: Gazebo sensors and joints"] --> Inputs["RGB-D and TF"]
    Robot["SHADOW / REAL: configured physical feeds"] --> Inputs
    Inputs --> Monitor["Read-only input monitor"]
    Inputs --> SLAM["RTAB-Map"]
    SLAM --> Frontier["Frontier preview"]
    SLAM --> RViz["RViz map and cloud"]
    Gazebo --> Capture["Joint observation recorder"]
    Capture --> Preview["Motion file and separate preview topic"]
    Inputs --> Perception["Optional YOLO and OCR"]
```

`full_system.launch.py` selects one input graph. SIM runs Gazebo or observes a
previously launched walking simulator. SHADOW and REAL in integrated bringup
consume configured physical feeds without starting a motion bridge.
The separately commissioned physical exploration launcher reuses the existing
SDK teleop gate. See [safety and limitations](SAFETY_AND_LIMITATIONS.md).
