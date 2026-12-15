# Robot mathematics

Vectors carry coordinates. Matrices approximate or exactly represent transformations depending on their construction. Keeping the source frame, destination frame and units next to each number prevents errors that still produce numerically plausible output.

## Worked example

For a planar point (x,y), a counterclockwise angle θ gives x′=x cosθ−y sinθ and y′=x sinθ+y cosθ. With (1,0) and π/2 rad, the result is (0,1). Add translation (2,3) to get (2,4). For a grid with origin x₀ and resolution r, column=floor((x−x₀)/r). With x=−0.01, x₀=0, r=0.05, the column is −1, outside the grid.

```python
from math import floor
assert floor((-0.01 - 0) / 0.05) == -1
```

## Read the implementation

[frontier_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) · lines 10–21 in the inspected worktree.

```python
class FrontierGrid:
    def __init__(self, cells, resolution, origin, clearance):
        self.resolution = resolution
        self.origin = origin
        free = cells == 0
        padded = np.pad(free, 1)
        distance = distance_transform_edt(padded)[1:-1, 1:-1] * resolution
        self.safe = distance > clearance
        unknown_distance = distance_transform_edt(cells >= 0) * resolution if np.any(cells < 0) else None
        self.frontiers = (self.safe & (unknown_distance <= clearance + max(.25, 2 * resolution))
                          if unknown_distance is not None else np.zeros_like(free))

```

```mermaid
flowchart LR
  N0["Map coordinates in meters"]
  N1["Subtract grid origin"]
  N2["Divide by meters per cell"]
  N3["Floor and check bounds"]
  N4["Index occupancy"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

Draw a grid with an offset origin and verify negative coordinates with floor rather than truncation.
