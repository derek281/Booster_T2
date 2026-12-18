"""Owns the rclpy context, the dashboard node and its executor thread.

rclpy is imported lazily so the backend (and its tests) run in mock mode on
machines without ROS 2. In ROS mode, start the backend from a shell where
``/opt/ros/humble/setup.bash`` and ``ros2_ws/install/setup.bash`` are sourced.
"""

from __future__ import annotations

import logging
import threading
import time
from typing import Any, Optional

from app.config.settings import Settings
from app.models.status import DataSource, Link, LinkState
from app.robots.booster_t2.adapter import BOOSTER_T2_ID
from app.robots.booster_t2.audio import AudioStore
from app.robots.booster_t2.cameras import CameraStore, classify_topic, discover_cameras
from app.robots.booster_t2.ros.topic_cache import TopicCache
from app.robots.booster_t2.subtitle_log import SubtitleLog
from app.services.mapping_store import GRAPH_TYPES, GraphTopic, MappingStore

logger = logging.getLogger(__name__)

NODE_NAME = "booster_t2_dashboard"


class RosManager:
    source = DataSource.ROS
    # Subscribes and publishes the Booster T2 bridge and robot topics only.
    robot_id = BOOSTER_T2_ID

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self.cache = TopicCache()
        self.subtitles = SubtitleLog()
        # Camera frames for the Teleop panels (read by BoosterT2Adapter.camera_streams);
        # streams are added as their topics appear on the ROS 2 graph.
        self.cameras = CameraStore()
        # The robot's microphone (Sensors page); capture sessions are opened while it is read.
        self.audio = AudioStore()
        self._audio_bridge: Any = None
        # RTAB-Map mapping (Navigation page): its outputs and the graph's camera / IMU topics.
        self.mapping = MappingStore(classify=classify_topic)
        self._mapping_bridge: Any = None
        self.exploration: Any = None
        self._context: Any = None
        self._node: Any = None
        self._executor: Any = None
        self._thread: Optional[threading.Thread] = None
        self._action_call: Any = None
        self._teleop: Any = None
        self._status_bridge: Any = None
        self._start_error: Optional[str] = None
        self._robot_error: Optional[str] = None
        self._robot_bridge: Any = None
        self._camera_bridge: Any = None
        self._graph_lock = threading.Lock()
        self._publisher_counts: dict[str, int] = {}

    def motion_rpc(self, api_id: int, body: str, timeout_s: float) -> tuple[int, str]:
        from booster_t2_actions.rpc_backend import RpcServiceUnavailable
        if self._action_call is None:
            raise RpcServiceUnavailable("ROS motion transport is not running")
        # Allow for both the local ROS hop and the SDK's one-second RPC wait.
        return self._action_call(api_id, body, timeout_s + 1.0)

    async def start(self) -> None:
        try:
            import rclpy
            from rclpy.context import Context
            from rclpy.executors import SingleThreadedExecutor

            from app.robots.booster_t2.ros.status_bridge import StatusBridge
            from app.robots.booster_t2.ros.teleop_bridge import TeleopBridge
        except ImportError as exc:
            self._start_error = (
                f"rclpy unavailable ({exc}). Source the installed ROS 2 setup script "
                "or set DASHBOARD_MOCK_MODE=true."
            )
            logger.error(self._start_error)
            return

        try:
            self._context = Context()
            # Explicit, so a persisted Settings value applies and the domain shown is the one joined
            # (ROS_DOMAIN_ID still wins: it overrides the persisted value in Settings).
            rclpy.init(context=self._context, domain_id=self._settings.ros_domain_id)
            self._node = rclpy.create_node(
                NODE_NAME,
                namespace=self._settings.ros_namespace or None,
                context=self._context,
            )
            topics = self._settings.topics
            if self._settings.profile != "simulation_ros":
                self._status_bridge = StatusBridge(self._node, self.cache, topics)
            if not self._settings.monitoring_only:
                self._teleop = TeleopBridge(self._node, topics)
                try:
                    from app.robots.booster_t2.actions import load_action_package

                    load_action_package()
                    from booster_t2_actions.rpc_backend import rclpy_rpc_call

                    self._action_call = rclpy_rpc_call(self._node, "/booster_t2/actions/rpc")
                except ImportError as exc:
                    logger.warning("Motion RPC unavailable: %s", exc)
            if self._settings.profile != "simulation_ros":
                try:
                    from app.robots.booster_t2.ros.robot_state_bridge import RobotStateBridge

                    self._robot_bridge = RobotStateBridge(
                        self._node,
                        self.cache,
                        self._settings.robot_topics,
                        self._settings.robot_summary_hz,
                        self.subtitles,
                    )
                except ImportError as exc:
                    self._robot_error = (
                        f"booster_interface not available ({exc}). Build ros2_ws and source "
                        "ros2_ws/install/setup.bash before starting the dashboard."
                    )
                    logger.error(self._robot_error)
            try:
                from app.robots.booster_t2.ros.camera_bridge import CameraBridge

                self._camera_bridge = CameraBridge(self._node, self.cameras)
            except ImportError as exc:
                self.cameras.set_setup_error(f"Camera images unavailable: sensor_msgs not importable ({exc})")
                logger.error("camera bridge not started: %s", exc)
            if self._settings.profile != "simulation_ros":
                try:
                    from app.robots.booster_t2.ros.audio_bridge import AudioBridge

                    self._audio_bridge = AudioBridge(self._node, self.audio)
                except ImportError as exc:
                    self.audio.set_setup_error(
                        f"Microphone unavailable: booster_msgs not importable ({exc}). Build ros2_ws "
                        "(colcon build --packages-select booster_msgs) and source ros2_ws/install/setup.bash."
                    )
                    logger.error("audio bridge not started: %s", exc)
            try:
                from app.robots.booster_t2.ros.mapping_bridge import MappingBridge

                self._mapping_bridge = MappingBridge(self._node, self.mapping)
            except ImportError as exc:
                self.mapping.set_setup_error(f"Mapping unavailable: nav_msgs not importable ({exc})")
                logger.error("mapping bridge not started: %s", exc)
            try:
                from app.robots.booster_t2.ros.exploration_bridge import ExplorationBridge

                self.exploration = ExplorationBridge(
                    self._node, simulated=self._settings.profile == "simulation_ros",
                    control=self._settings.profile == "guarded_control",
                )
            except ImportError as exc:
                logger.warning("Exploration monitoring unavailable: %s", exc)
            # Graph queries run on the executor thread; the API reads a copy.
            self._node.create_timer(1.0, self._refresh_graph)
            self._executor = SingleThreadedExecutor(context=self._context)
            self._executor.add_node(self._node)
            self._thread = threading.Thread(
                target=self._spin, name="ros-executor", daemon=True
            )
            self._thread.start()
            logger.info("ROS 2 node %s started", NODE_NAME)
        except Exception as exc:  # noqa: BLE001 - surface any init failure
            self._start_error = f"ROS 2 initialization failed: {exc}"
            logger.exception(self._start_error)

    def _spin(self) -> None:
        try:
            self._executor.spin()
        except Exception:  # noqa: BLE001 - executor ends on shutdown
            logger.exception("ROS executor stopped")

    def _refresh_graph(self) -> None:
        topics = self._settings.topics
        counts = {
            name: self._node.count_publishers(name)
            for name in (
                topics.bridge_status,
                topics.bridge_capabilities,
                topics.teleop_status,
            )
        }
        with self._graph_lock:
            self._publisher_counts = counts
        if self.exploration is not None:
            self.exploration.refresh_publishers()
        graph = self._node.get_topic_names_and_types()
        # The image, camera info and IMU topics that have publishers decide what mapping can use.
        self.mapping.set_graph([GraphTopic(name, tuple(types), self._node.count_publishers(name))
                                for name, types in graph if GRAPH_TYPES.intersection(types)])
        if self._camera_bridge is not None:
            only = set(self._settings.camera_topics) or None
            for spec in discover_cameras(graph, only):
                if self.cameras.add(spec):
                    self._camera_bridge.subscribe(spec)
                    logger.info("camera stream %s: %s", spec.key, spec.topic)
        for spec in self.cameras.specs:
            self.cameras.set_publishers(spec.key, self._node.count_publishers(spec.topic))

    async def stop(self) -> None:
        self._action_call = None
        if self._teleop is not None:
            # Leave the teleop node in a released state when the dashboard
            # goes away. The ROS watchdog would stop it anyway.
            try:
                self._teleop.publish_cmd_vel(0.0, 0.0, 0.0)
                self._teleop.publish_deadman(False)
            except Exception:  # noqa: BLE001
                logger.exception("Failed to publish release on shutdown")
        if self._audio_bridge is not None:
            try:
                self._audio_bridge.shutdown()  # stop + destroy the capture session on the robot
            except Exception:  # noqa: BLE001
                logger.exception("Failed to close the audio capture session on shutdown")
        if self._executor is not None:
            self._executor.shutdown()
        if self._node is not None:
            self._node.destroy_node()
        if self._context is not None and self._context.ok():
            self._context.shutdown()
        if self._thread is not None:
            self._thread.join(timeout=2.0)

    def backend_ros_link(self) -> Link:
        if self._start_error:
            return Link(state=LinkState.ERROR, detail=self._start_error)
        if self._context is None or not self._context.ok():
            return Link(state=LinkState.DISCONNECTED, detail="rclpy not running")
        if self._settings.monitoring_only:
            state = self.cache.get(self._settings.robot_topics.low_state)
            if state is not None and 1000 * (time.monotonic() - state.received_mono) <= self._settings.robot_stale_ms:
                return Link(state=LinkState.CONNECTED, detail="Receiving robot state on ROS 2")
            cameras = self.cameras.snapshot(self.robot_id, "").cameras
            if any(camera.state.value == "LIVE" for camera in cameras):
                return Link(state=LinkState.CONNECTED, detail="Receiving camera frames on ROS 2")
            return Link(state=LinkState.UNKNOWN, detail="ROS 2 is running; waiting for fresh state or camera frames")
        topics = self._settings.topics
        with self._graph_lock:
            counts = dict(self._publisher_counts)
        if not counts:
            return Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
        bridge = counts.get(topics.bridge_status, 0) > 0
        teleop = counts.get(topics.teleop_status, 0) > 0
        if bridge and teleop:
            return Link(state=LinkState.CONNECTED, detail="Bridge and teleop nodes found")
        if bridge or teleop:
            missing = "teleop" if bridge else "bridge"
            return Link(
                state=LinkState.DEGRADED,
                detail=f"{missing} node not publishing",
            )
        return Link(
            state=LinkState.DISCONNECTED,
            detail="No booster_t2_ros_bridge publishers found",
        )

    def ros_robot_link(self) -> Link:
        """Configuration-level robot link. The live state is derived from
        robot topic freshness in robot_translator; this only reports errors
        that prevent reading the robot at all."""
        if self._start_error:
            return Link(state=LinkState.ERROR, detail=self._start_error)
        if self._robot_error:
            return Link(state=LinkState.ERROR, detail=self._robot_error)
        return Link(state=LinkState.UNKNOWN, detail="Waiting for robot topics")

    def _require_teleop(self) -> Any:
        if self._teleop is None:
            raise RuntimeError(self._start_error or "ROS 2 not running")
        return self._teleop

    def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None:
        self._require_teleop().publish_cmd_vel(vx, vy, vyaw)

    def publish_deadman(self, held: bool) -> None:
        self._require_teleop().publish_deadman(held)

    def publish_execute_request(self, requested: bool) -> None:
        self._require_teleop().publish_execute_request(requested)
