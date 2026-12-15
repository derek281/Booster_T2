# Autonomous Exploration Fundamentals

SLAM estimates a map and pose together. Localization estimates pose in a frame. A global planner proposes a route. Local navigation chooses commands and checks immediate constraints. Exploration chooses destinations that reveal more space. Locomotion turns a request into a gait.

Imagine a camera observing floor up to a doorway. A reachable known-free cell near the doorway is an approach; unknown cells beyond the doorway remain unverified. The next observation may reveal a hallway. Obstacles, pose uncertainty and the humanoid body can make an apparently open route unusable.

```mermaid
flowchart LR
  S0["Observe"]
  S1["Map and TF"]
  S2["Reachable approach"]
  S3["Plan and preview"]
  S4["New observation"]
  S0 --> S1 --> S2 --> S3 --> S4
```

[Occupancy Grid Processing](08_OCCUPANCY_GRID_PROCESSING.md) · [Frontier Detection Algorithm](09_FRONTIER_DETECTION_ALGORITHM.md) · [Frontier Selection Algorithm](10_FRONTIER_SELECTION_ALGORITHM.md) · [Humanoid Navigation Constraints](18_HUMANOID_NAVIGATION_CONSTRAINTS.md)



[Start here](00_START_HERE.md)
