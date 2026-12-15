# EXP-005 Stopped explorer can leave retained route visible

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md)

## 8.1 Fault identification

**P2** · Confirmed source behavior; deployment consequence requires verification. Scope is physical commissioning and isolated Linux/mock verification. Source [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py#L151), line 151. The impact is conditional on the configured command or visualization path. Occurrence frequency on a physical robot is unmeasured.

## 8.2 Fault symptoms

RViz may continue displaying the earlier route after the explorer has stopped for missing data. This is a predicted symptom from static inspection.

## 8.3 Root cause

A stale map or missing/future TF causes tick to call stop. stop emits a zero preview and status but does not clear the retained Path. Cancel and invalidated-segment handling clear the path explicitly. A stale display is therefore possible without actual movement.

```text

    def stop(self, reason):
        self.progress_at = time.monotonic()
        self.send(Twist())
```

## 8.4 Failure mechanism

The above boundary sits between input reception and downstream response. Fault propagation and the responsible process are traced in the [command path review](../01_COMPLETE_PROJECT_FAULT_REPORT.md#follow-up-command-and-data-path-review).

## 8.5 Diagnostic procedure

On an isolated sourced Linux observer or approved stationary ROS terminal run:

```bash
timeout 8s ros2 topic echo --once --qos-durability transient_local /booster_t2/autonomy/status
```

Endpoint inspection should show the intended, documented writer or receiver. A graph snapshot alone cannot verify physical response. Confirm the observed issue in an offline/mock fixture before authorizing further work.

## 8.6 Step-by-step repair

1. Keep motion disabled and preserve the original logs, selected overlay and graph observations.
2. Treat freshness and status as the readiness checks. When troubleshooting, distinguish retained visualization from an actively executable route.
3. Propose clearing the retained Path specifically when map or localization is invalidated, or carry an explicit validity signal for the UI. Verify with a fixture that first publishes a valid route, then withholds TF and finally presents a new map. This is a proposed change and test, not a deployed patch.

## 8.7 Alternative repair methods

Use a reduced passive profile to isolate the failing handoff. For diagnostics, ordinary RViz and a passive ROS CLI avoid the dashboard command-writer path. For implementation verification a mock or replay is reproducible offline.

## 8.8 Offline repair

No additional software dependency has been identified for this correction. Use the matching ARM64/Kilted staging overlay and the versioned source and fixtures. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Propose clearing the retained Path specifically when map or localization is invalidated, or carry an explicit validity signal for the UI. Verify with a fixture that first publishes a valid route, then withholds TF and finally presents a new map. Physical evidence remains a separate commissioning gate.

## 8.10 Rollback

Restore the prior staged overlay and original observation configuration. Keep physical execution disabled and restart only the owning passive process. Follow [recovery and rollback](../21_RECOVERY_AND_ROLLBACK_GUIDE.md) for any uncertain physical state.

## 8.11 Related faults

- [EXP-002](EXP-002_NO_REACHABLE_FRONTIER_OR_STALE_OCCUPANCY.md)
- [SLAM-005](SLAM-005_RVIZ_FIXED_FRAME_OR_CLOUD_QOS_DOES_NOT_MATCH.md)
