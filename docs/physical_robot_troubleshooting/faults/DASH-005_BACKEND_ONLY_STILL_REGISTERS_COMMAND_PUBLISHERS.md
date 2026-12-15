# DASH-005 Backend only still registers command publishers

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md)

## 8.1 Fault identification

**P0** · Confirmed source behavior; deployment consequence requires verification. Scope is physical commissioning and isolated Linux/mock verification. Source [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py#L95), line 95. The impact is conditional on the configured command or visualization path. Occurrence frequency on a physical robot is unmeasured.

## 8.2 Fault symptoms

A nominal monitoring client changes command endpoint ownership even before anyone presses a UI key. The physical explorer can refuse motion because its exclusive writer test sees the dashboard. This is a predicted symptom from static inspection.

## 8.3 Root cause

The backend-only shell script does not start a motion bridge, but the ROS adapter still constructs a TeleopBridge. Its constructor advertises Twist, deadman and execute publishers, and the adapter wires an SDK action RPC client. A connected, already-armed bridge changes the risk of requests from this backend.

```text
            self._status_bridge = StatusBridge(self._node, self.cache, topics)
            self._teleop = TeleopBridge(self._node, topics)
            from app.robots.booster_t2.actions import load_action_package
            load_action_package()
```

## 8.4 Failure mechanism

The above boundary sits between input reception and downstream response. Fault propagation and the responsible process are traced in the [command path review](../01_COMPLETE_PROJECT_FAULT_REPORT.md#follow-up-command-and-data-path-review).

## 8.5 Diagnostic procedure

On an isolated sourced Linux observer or approved stationary ROS terminal run:

```bash
ros2 topic info -v /booster_t2/teleop/cmd_vel
```

Endpoint inspection should show the intended, documented writer or receiver. A graph snapshot alone cannot verify physical response. Confirm the observed issue in an offline/mock fixture before authorizing further work.

## 8.6 Step-by-step repair

1. Keep motion disabled and preserve the original logs, selected overlay and graph observations.
2. Check the publisher identities from an approved ROS observer. Before relying on a dashboard as a command-free monitor, require a separately verified observation profile. Until then use passive CLI/RViz with motion disarmed.
3. On an isolated branch introduce an explicit observation capability that does not construct TeleopBridge or an action request client and rejects the associated API operations. Test the ROS graph both before and after initialization. Test status and camera endpoints independently. This is a proposed change and test, not a deployed patch.

## 8.7 Alternative repair methods

Use a reduced passive profile to isolate the failing handoff. For diagnostics, ordinary RViz and a passive ROS CLI avoid the dashboard command-writer path. For implementation verification a mock or replay is reproducible offline.

## 8.8 Offline repair

No additional software dependency has been identified for this correction. Use the matching ARM64/Kilted staging overlay and the versioned source and fixtures. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

On an isolated branch introduce an explicit observation capability that does not construct TeleopBridge or an action request client and rejects the associated API operations. Test the ROS graph both before and after initialization. Test status and camera endpoints independently. Physical evidence remains a separate commissioning gate.

## 8.10 Rollback

Restore the prior staged overlay and original observation configuration. Keep physical execution disabled and restart only the owning passive process. Follow [recovery and rollback](../21_RECOVERY_AND_ROLLBACK_GUIDE.md) for any uncertain physical state.

## 8.11 Related faults

- [DASH-001](DASH-001_ROS_DASHBOARD_WRAPPER_REQUESTS_PHYSICAL_EXECUTION.md)
- [SAFE-001](SAFE-001_PUBLISHER_COUNT_IS_NOT_GLOBAL_COMMAND_ARBITRATION.md)
