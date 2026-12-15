# Grid geometry and BFS

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 10–21

Scale distance transforms and form the candidate mask.

```python
  10  class FrontierGrid:
  11      def __init__(self, cells, resolution, origin, clearance):
  12          self.resolution = resolution
  13          self.origin = origin
  14          free = cells == 0
  15          padded = np.pad(free, 1)
  16          distance = distance_transform_edt(padded)[1:-1, 1:-1] * resolution
  17          self.safe = distance > clearance
  18          unknown_distance = distance_transform_edt(cells >= 0) * resolution if np.any(cells < 0) else None
  19          self.frontiers = (self.safe & (unknown_distance <= clearance + max(.25, 2 * resolution))
  20                            if unknown_distance is not None else np.zeros_like(free))
  21  
```

## Lines 23–35

Map/cell conversion and sampled segment checks.

```python
  23          return tuple(floor((value - offset) / self.resolution) for value, offset in zip(point, self.origin))
  24  
  25      def point(self, cell):
  26          return tuple(offset + (value + .5) * self.resolution for value, offset in zip(cell, self.origin))
  27  
  28      def clear(self, cell):
  29          x, y = cell
  30          return 0 <= y < self.safe.shape[0] and 0 <= x < self.safe.shape[1] and bool(self.safe[y, x])
  31  
  32      def segment_clear(self, start, end):
  33          steps = max(1, int(hypot(end[0] - start[0], end[1] - start[1]) / (self.resolution * .25)) + 1)
  34          return all(self.clear(self.cell(tuple(a + (b - a) * i / steps for a, b in zip(start, end))))
  35                     for i in range(steps + 1))
```

## Lines 37–57

Deque expansion and parent backlinks.

```python
  37      def route(self, position, visited):
  38          start = self.cell(position)
  39          if not self.clear(start):
  40              return []
  41          parents = {start: None}
  42          queue = deque([start])
  43          while queue:
  44              x, y = cell = queue.popleft()
  45              point = self.point(cell)
  46              if (self.frontiers[y, x] and hypot(point[0] - position[0], point[1] - position[1]) >= .45
  47                      and all(hypot(point[0] - a, point[1] - b) >= .40 for a, b in visited)):
  48                  path = []
  49                  while cell != start:
  50                      path.append(self.point(cell))
  51                      cell = parents[cell]
  52                  return path[::-1]
  53              for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
  54                  if neighbor not in parents and self.clear(neighbor):
  55                      parents[neighbor] = cell
  56                      queue.append(neighbor)
  57          return []
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
