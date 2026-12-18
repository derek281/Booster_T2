"""Select a reachable approach to unknown space through cleared map cells."""

from collections import deque
from math import floor, hypot

import numpy as np
from scipy.ndimage import distance_transform_edt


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

    def cell(self, point):
        return tuple(floor((value - offset) / self.resolution) for value, offset in zip(point, self.origin))

    def point(self, cell):
        return tuple(offset + (value + .5) * self.resolution for value, offset in zip(cell, self.origin))

    def clear(self, cell):
        x, y = cell
        return 0 <= y < self.safe.shape[0] and 0 <= x < self.safe.shape[1] and bool(self.safe[y, x])

    def segment_clear(self, start, end):
        steps = max(1, int(hypot(end[0] - start[0], end[1] - start[1]) / (self.resolution * .25)) + 1)
        return all(self.clear(self.cell(tuple(a + (b - a) * i / steps for a, b in zip(start, end))))
                   for i in range(steps + 1))

    def route(self, position, visited, goal=None):
        start = self.cell(position)
        if not self.clear(start) or (goal is not None and not self.clear(self.cell(goal))):
            return []
        end = self.cell(goal) if goal is not None else None
        parents = {start: None}
        queue = deque([start])
        while queue:
            x, y = cell = queue.popleft()
            point = self.point(cell)
            if cell == end or (end is None and self.frontiers[y, x] and hypot(point[0] - position[0], point[1] - position[1]) >= .45
                    and all(hypot(point[0] - a, point[1] - b) >= .40 for a, b in visited)):
                path = []
                while cell != start:
                    path.append(self.point(cell))
                    cell = parents[cell]
                path.reverse()
                return path if goal is None else [*path[:-1], goal]
            for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if neighbor not in parents and self.clear(neighbor):
                    parents[neighbor] = cell
                    queue.append(neighbor)
        return []
