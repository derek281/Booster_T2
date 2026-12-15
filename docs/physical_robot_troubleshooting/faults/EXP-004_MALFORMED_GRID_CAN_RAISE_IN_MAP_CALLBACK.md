# EXP-004 Malformed grid can raise in map callback

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md)

## 8.1 Fault identification

**P1** · Confirmed source defect. Scope is physical commissioning and isolated Linux/mock verification. Source [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py#L105), line 105. The impact is conditional on the configured command or visualization path. Occurrence frequency on a physical robot is unmeasured.

## 8.2 Fault symptoms

An invalid occupancy packet can stop the explorer callback path or process. Positive route/navigation state from earlier data may remain visible to observers. This is a predicted symptom from static inspection.

## 8.3 Root cause

map_received checks the grid dimensions and maximum cell count but does not check that the data length equals width multiplied by height before NumPy reshape. Wrong-length data can raise ValueError in the callback.

```text
            return
        cells = np.asarray(msg.data, dtype=np.int8).reshape(info.height, info.width)
        self.grid = FrontierGrid(cells, resolution, (origin.position.x, origin.position.y), self.clearance)
        self.map_stamp = msg.header.stamp
```

## 8.4 Failure mechanism

The above boundary sits between input reception and downstream response. Fault propagation and the responsible process are traced in the [command path review](../01_COMPLETE_PROJECT_FAULT_REPORT.md#follow-up-command-and-data-path-review).

## 8.5 Diagnostic procedure

On an isolated sourced Linux observer or approved stationary ROS terminal run:

```bash
ros2 topic info -v /rtabmap/map
```

Endpoint inspection should show the intended, documented writer or receiver. A graph snapshot alone cannot verify physical response. Confirm the observed issue in an offline/mock fixture before authorizing further work.

## 8.6 Step-by-step repair

1. Keep motion disabled and preserve the original logs, selected overlay and graph observations.
2. First identify the grid publisher and preserve the original sample. Do not repair map dimensions in a subscriber using guessed data.
3. In map_received, reject length != width * height before constructing FrontierGrid, invalidate the cached map and clear the displayed route. In offline fixtures inject empty, one-short, one-long and valid data. Assert stop gating and later recovery. This is a proposed change and test, not a deployed patch.

## 8.7 Alternative repair methods

Use a reduced passive profile to isolate the failing handoff. For diagnostics, ordinary RViz and a passive ROS CLI avoid the dashboard command-writer path. For implementation verification a mock or replay is reproducible offline.

## 8.8 Offline repair

No additional software dependency has been identified for this correction. Use the matching ARM64/Kilted staging overlay and the versioned source and fixtures. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

In map_received, reject length != width * height before constructing FrontierGrid, invalidate the cached map and clear the displayed route. In offline fixtures inject empty, one-short, one-long and valid data. Assert stop gating and later recovery. Physical evidence remains a separate commissioning gate.

## 8.10 Rollback

Restore the prior staged overlay and original observation configuration. Keep physical execution disabled and restart only the owning passive process. Follow [recovery and rollback](../21_RECOVERY_AND_ROLLBACK_GUIDE.md) for any uncertain physical state.

## 8.11 Related faults

- [EXP-002](EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md)
- [INT-003](INT-003_PRODUCER_EXITS_WHILE_PANEL_STAYS_ONLINE.md)
