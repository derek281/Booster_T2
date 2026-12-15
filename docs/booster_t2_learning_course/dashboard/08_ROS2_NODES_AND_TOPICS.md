# Dashboard · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [settings.py](../../../Booster_T2/dashboard/backend/app/config/settings.py) | 134 | `# The SDK's battery publish rate is not documented: allow a slow publisher.` |
| [status.py](../../../Booster_T2/dashboard/backend/app/models/status.py) | 204 | `Fields the bridge does not publish yet stay ''None'' rather than being` |
| [audio.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py) | 292 | `endpoints are on the graph; ''subscribe(dds_topic)'' makes frames of that` |
| [audio.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py) | 297 | `subscribe: Callable[[str], None], clock: Callable[[], float] = time.monotonic) -> None:` |
| [audio.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py) | 301 | `self._subscribe = subscribe` |
| [mock_feed.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py) | 4 | `teleop node publish, and writes it into a TopicCache, so the real translation` |
| [audio_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py) | 60 | `self._publishers[method] = node.create_publisher(RpcReqMsg, name + "Req", rpc_qos)` |
| [audio_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py) | 61 | `self._responses[method] = node.create_subscription(RpcRespMsg, name + "Resp", self._on_response, rpc_qos)` |
| [audio_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py) | 85 | `self._publishers[method].publish(msg)` |
| [audio_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py) | 107 | `self._frame_subscriptions[dds_topic] = self._node.create_subscription(self._frame_type, name, self._on_frame, qos)` |
| [camera_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py) | 4 | `''subscribe'' once per stream. sensor_msgs/CompressedImage is relayed` |
| [camera_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py) | 30 | `def subscribe(self, spec: CameraSpec) -> None:` |
| [camera_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py) | 34 | `self._subscriptions.append(self._node.create_subscription(self._types[spec.compressed], spec.topic, callback, self._qos))` |
| [mapping_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py) | 30 | `node.create_subscription(String, STATUS_TOPIC, lambda m: store.put_status(m.data), 1),` |
| [mapping_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py) | 31 | `node.create_subscription(OccupancyGrid, MAP_TOPIC, self._on_grid, latched),` |
| [robot_state_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py) | 80 | `node.create_subscription(msg_type, topic, _Throttle(topic, cache, fn, period), qos_profile_sensor_data)` |
| [robot_state_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_state_bridge.py) | 94 | `self._subscriptions.append(node.create_subscription(Subtitle, topics.ai_subtitle, on_subtitle, qos))` |
| [ros_manager.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py) | 141 | `self._node.create_timer(1.0, self._refresh_graph)` |
| [ros_manager.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py) | 179 | `self._camera_bridge.subscribe(spec)` |
| [ros_manager.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py) | 193 | `logger.exception("Failed to publish release on shutdown")` |
| [status_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/status_bridge.py) | 22 | `node.create_subscription(` |
| [teleop_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py) | 24 | `self._cmd_vel = node.create_publisher(Twist, topics.teleop_cmd_vel, 1)` |
| [teleop_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py) | 25 | `self._deadman = node.create_publisher(Bool, topics.teleop_deadman, 10)` |
| [teleop_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py) | 26 | `self._execute = node.create_publisher(` |
| [teleop_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py) | 35 | `self._cmd_vel.publish(msg)` |
| [teleop_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py) | 38 | `self._deadman.publish(self._bool_type(data=bool(held)))` |
| [teleop_bridge.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/ros/teleop_bridge.py) | 41 | `self._execute.publish(self._bool_type(data=bool(requested)))` |
| [safety.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py) | 3 | `Only what the Booster robot and its application already publish and the` |
| [teleop_service.py](../../../Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py) | 41 | `"""HTTP 503 ''RUNTIME_UNAVAILABLE'' (retryable): the feed could not publish."""` |
| [perception.py](../../../Booster_T2/dashboard/backend/app/robots/perception.py) | 268 | `sections[key] = section(key, SensorState.NOT_REPORTED, reason=f"{source.name} does not publish {SECTION_LABELS[key].lower()}")` |
| [lifecycle.py](../../../Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py) | 11 | `Without DDS ownership there is no participant to subscribe on; it refuses.` |
| [command_policy.py](../../../Booster_T2/dashboard/backend/app/services/command_policy.py) | 38 | `a publish failure itself). Software modes need neither the runtime nor the` |
| [host_stats.py](../../../Booster_T2/dashboard/backend/app/services/host_stats.py) | 3 | `Robots do not publish their own CPU / GPU load to the dashboard, so the` |
| [telemetry_hub.py](../../../Booster_T2/dashboard/backend/app/services/telemetry_hub.py) | 148 | `def subscribe(self) -> asyncio.Queue[DashboardSnapshot]:` |
| [telemetry.py](../../../Booster_T2/dashboard/backend/app/websocket/telemetry.py) | 32 | `queue = services.hub.subscribe()` |
| [useSensorView.ts](../../../Booster_T2/dashboard/frontend/src/hooks/useSensorView.ts) | 49 | `// Event topics (stale_after_ms 0) publish on change only: received = current.` |
| [robotScopedStore.ts](../../../Booster_T2/dashboard/frontend/src/stores/robotScopedStore.ts) | 34 | `useRobotStore.subscribe((state, prev) => {` |
| [telemetryStore.ts](../../../Booster_T2/dashboard/frontend/src/stores/telemetryStore.ts) | 81 | `useRobotStore.subscribe((state, prev) => {` |
| [api.ts](../../../Booster_T2/dashboard/frontend/src/types/api.ts) | 358 | `/** Future sensor pages; the backend does not publish sensors yet. */` |
| [keyboardTeleop.ts](../../../Booster_T2/dashboard/frontend/src/utils/keyboardTeleop.ts) | 5 | `* effects (publish deadman / execute request / STOP) that the hook performs.` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
