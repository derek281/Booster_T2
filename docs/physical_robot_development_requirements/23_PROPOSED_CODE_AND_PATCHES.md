# Proposed code and unapplied patches

Each patch below is a review slice against the current working tree. The alternatives remain opt-in. None of these patches was applied.

## A. Passive dashboard default

The shell launcher currently asks for SDK and physical execution parameters. Turning both defaults off preserves the process and its ROS status interface while separating physical bridge commissioning. This does not eliminate dashboard writers. B addresses that separate issue.

```diff
--- a/Booster_T2/dashboard/scripts/start_dashboard.sh
+++ b/Booster_T2/dashboard/scripts/start_dashboard.sh
@@ -198,8 +198,8 @@
         ros2 run \
             booster_t2_ros_bridge \
             booster_t2_teleop_node --ros-args \
-            -p sdk_backend_enabled:=true \
-            -p physical_execution_enabled:=true \
+            -p sdk_backend_enabled:=false \
+            -p physical_execution_enabled:=false \
             -p sdk_domain_id:="${BOOSTER_SDK_DOMAIN:-0}" \
             -p sdk_network_interface:="${BOOSTER_IFACE:-eth0}" &
 
```

## B. Command-free dashboard observer

Add an opt-in environment switch for a true observer mode. The settings object remains unchanged. The existing manager guard and action RPC guard must reject callers when no writer/client exists. Check the route error mapping and UI capability presentation in an isolated fixture before integrating this option. No actuation setting is granted by changing the value back.

```diff
--- a/Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py
+++ b/Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py
@@ -6,6 +6,8 @@
 """
 
 from __future__ import annotations
+
+import os
 
 import logging
 import threading
@@ -92,11 +94,12 @@
             )
             topics = self._settings.topics
             self._status_bridge = StatusBridge(self._node, self.cache, topics)
-            self._teleop = TeleopBridge(self._node, topics)
-            from app.robots.booster_t2.actions import load_action_package
-            load_action_package()
-            from booster_t2_actions.rpc_backend import rclpy_rpc_call
-            self._action_call = rclpy_rpc_call(self._node, "/booster_t2/actions/rpc")
+            if os.environ.get("DASHBOARD_OBSERVATION_ONLY", "0") != "1":
+                self._teleop = TeleopBridge(self._node, topics)
+                from app.robots.booster_t2.actions import load_action_package
+                load_action_package()
+                from booster_t2_actions.rpc_backend import rclpy_rpc_call
+                self._action_call = rclpy_rpc_call(self._node, "/booster_t2/actions/rpc")
             try:
                 from app.robots.booster_t2.ros.robot_state_bridge import RobotStateBridge
 
```

Validate in a mock graph with observation mode on and off. In observation mode verify that no velocity, execute, deadman or action RPC publishers are registered, while configured camera and status subscriptions still initialize. Validate the HTTP API returns an unavailable/denied response without uncaught exceptions. UI capability presentation needs its own acceptance check.

## C. Reject malformed frontier grids

A wrong-length payload otherwise reaches NumPy reshape. Reject the malformed map, invalidate the cached grid and clear the published path. The timer then reports missing grid and does not proceed with that map. This patch changes failure handling only.

```diff
--- a/Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py
+++ b/Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py
@@ -102,6 +102,12 @@
                 or not self.source_fresh(msg.header.stamp, 4.0)):
             self.grid = None
             return
+        if len(msg.data) != info.width * info.height:
+            self.grid = None
+            self.route.clear()
+            self.show_path(())
+            self.stop("Invalid occupancy grid payload length")
+            return
         cells = np.asarray(msg.data, dtype=np.int8).reshape(info.height, info.width)
         self.grid = FrontierGrid(cells, resolution, (origin.position.x, origin.position.y), self.clearance)
         self.map_stamp = msg.header.stamp
```

Verify in an isolated fixture: short/long payloads invalidate the route, no exception is raised, valid message still plans. Isolate callback and motion-gate tests; never publish malformed data on the hardware network.

## D. Separate SHADOW source age from receipt age

This illustrative one-second budget assumes a verified common ROS clock. Keep the existing monotonic receipt check and retain simulation's positive source stamp validation. Clear previously accepted feedback and halt preview promptly when an incompatible source stamp is observed. Review valid source update rates before adopting the bound.

```diff
--- a/Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py
+++ b/Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py
@@ -45,6 +45,13 @@
         if (stamp <= 0 or not msg.name or len(msg.position) != len(msg.name)
                 or len(set(msg.name)) != len(msg.name) or not all(map(math.isfinite, msg.position))):
             return
+        if self.mode != "SIM":
+            source_age = self.get_clock().now().nanoseconds - stamp
+            if not 0 <= source_age <= 1_000_000_000:
+                self.latest = None
+                self.preview.clear()
+                self.status.publish(String(data="Hardware joint stamp is outside the accepted clock window"))
+                return
         self.latest = (msg, time.monotonic())
         if self.recording is None:
             return
```

Check valid/future/stale timestamps, replay behavior, no actuator publisher and positive SIM behavior. This patch addresses age only. Identity, duplicate observations, explicit clock epoch handling and measured tolerances remain separate requirements.

## Stage these patches

Apply only after explicit authorization in a staged checkout. For A use shell syntax checks and inspect the wrapper's process arguments in an isolated mock test. For B test adapter initialization, endpoint ownership and API denial. For C and D build the corresponding existing ROS package in a fresh overlay and use synthetic stimuli. For rollback keep an approved prior overlay and back up the original launch or settings. Do not downgrade vendor firmware as part of application rollback.

The broader motion-owner design is specified in the safety chapter. Its parameters, SDK transport timing and stop guarantees need vendor and target evidence before a deployable implementation is appropriate.
