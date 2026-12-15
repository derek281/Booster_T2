# Autonomous exploration · Software Architecture

Load a map and pose, filter by clearance, extract reachable candidates and plan. The simulated walker and the physical frontier node are different controller paths.

```mermaid
flowchart LR
  N0["physical_exploration.launch.py"]
  N1["physical_frontier.py"]
  N2["frontier_route.py"]
  N3["t2_frontier_explorer.py"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
