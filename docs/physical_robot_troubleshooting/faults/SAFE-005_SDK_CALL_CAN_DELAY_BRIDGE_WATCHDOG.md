# SAFE-005 Sdk call can delay bridge watchdog

[Fault index](../19_FAULT_INDEX_AND_DECISION_TREE.md)

## 8.1 Fault identification

**P0** · Confirmed callback structure; predicted timing fault. Scope is physical commissioning and isolated Linux/mock verification. Source [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp#L657), line 657. The impact is conditional on the configured command or visualization path. Occurrence frequency on a physical robot is unmeasured.

## 8.2 Fault symptoms

During a slow or blocked SDK request, subsequent stop callbacks can be delayed even though a watchdog interval is configured. No physical latency was measured. This is a predicted symptom from static inspection.

## 8.3 Root cause

The executable spins the node in a single executor path. HandleCmdVel calls wrapper_.Request synchronously. The wall watchdog and deadman callbacks also need the executor. Source inspection has not established a sufficiently short worst-case duration for the native call.

```text

    rclcpp::spin(
        node);

```

## 8.4 Failure mechanism

The above boundary sits between input reception and downstream response. Fault propagation and the responsible process are traced in the [command path review](../01_COMPLETE_PROJECT_FAULT_REPORT.md#follow-up-command-and-data-path-review).

## 8.5 Diagnostic procedure

On an isolated sourced Linux observer or approved stationary ROS terminal run:

```bash
rg -n 'create_wall_timer|wrapper_.Request|rclcpp::spin' Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp
```

Endpoint inspection should show the intended, documented writer or receiver. A graph snapshot alone cannot verify physical response. Confirm the observed issue in an offline/mock fixture before authorizing further work.

## 8.6 Step-by-step repair

1. Keep motion disabled and preserve the original logs, selected overlay and graph observations.
2. Do not qualify a stop-time target from the timer period alone. Measure delay with a stalled mock SDK and validate an independent manufacturer-authorized stop boundary.
3. Mock test release while SDK request blocks, record actual callback latency, and prove bounded transport timeouts or an independent supervised stop boundary before promoting any concurrency changes. This is a proposed change and test, not a deployed patch.

## 8.7 Alternative repair methods

Use a reduced passive profile to isolate the failing handoff. For diagnostics, ordinary RViz and a passive ROS CLI avoid the dashboard command-writer path. For implementation verification a mock or replay is reproducible offline.

## 8.8 Offline repair

No additional software dependency has been identified for this correction. Use the matching ARM64/Kilted staging overlay and the versioned source and fixtures. See the [offline guide](../03_OFFLINE_INSTALLATION_GUIDE.md).

## 8.9 Verification after repair

Mock test release while SDK request blocks, record actual callback latency, and prove bounded transport timeouts or an independent supervised stop boundary before promoting any concurrency changes. Physical evidence remains a separate commissioning gate.

## 8.10 Rollback

Restore the prior staged overlay and original observation configuration. Keep physical execution disabled and restart only the owning passive process. Follow [recovery and rollback](../21_RECOVERY_AND_ROLLBACK_GUIDE.md) for any uncertain physical state.

## 8.11 Related faults

- [SAFE-002](SAFE-002_SDK_COMMUNICATION_LOSS_PREVENTS_CONFIRMING_SOFTWARE_STOP.md)
- [SDK-002](SDK-002_VENDOR_MODE_OR_EXECUTION_GATE_BLOCKS_CONTROL.md)
