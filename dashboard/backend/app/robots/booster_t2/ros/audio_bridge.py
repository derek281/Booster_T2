"""ROS 2 transport for the robot's audio service (Microphone panel).

Hosts the client side of the Booster RPC channels used for capture
(``/booster/audio/<method>Req`` / ``...Resp`` with ``booster_msgs`` RpcReqMsg /
RpcRespMsg) and the subscription to the frame topic the service names. A
worker thread runs ``AudioSessionController.step`` (calls block until the
reply arrives on the executor thread). Requires ``booster_msgs`` from
ros2_ws (ros2_ws/src/booster_sdk_msgs).
"""

from __future__ import annotations

import json
import logging
import sys
import threading
import uuid
from typing import Any

from app.robots.booster_t2.audio import (
    CHANNEL_PREFIX,
    METHODS,
    RC_TIMEOUT,
    AudioCallError,
    AudioSessionController,
    AudioStore,
    parse_reply,
    request_header,
    ros_topic,
)

logger = logging.getLogger(__name__)

STEP_S = 0.2


class AudioBridge:
    def __init__(self, node: Any, store: AudioStore) -> None:
        # Imported lazily: requires a sourced ROS 2 environment with ros2_ws built.
        from booster_msgs.audio import AudioCaptureFrameTopic
        from booster_msgs.msg import RpcReqMsg, RpcRespMsg
        from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy

        self._node = node
        self._req_type = RpcReqMsg
        self._frame_type = AudioCaptureFrameTopic
        # Requests: reliable, volatile (the SDK uses transient-local, which would replay
        # old requests to a service that restarts; volatile matches its reader too).
        rpc_qos = QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=10, reliability=ReliabilityPolicy.RELIABLE,
                             durability=DurabilityPolicy.VOLATILE)
        self._frame_qos_args = dict(history=HistoryPolicy.KEEP_LAST, depth=64, reliability=ReliabilityPolicy.BEST_EFFORT,
                                    durability=DurabilityPolicy.VOLATILE)
        self._qos_type = QoSProfile
        self._lock = threading.Lock()
        self._pending: dict[str, list[Any]] = {}  # uuid -> [event, reply]
        self._publishers: dict[str, Any] = {}
        self._responses: dict[str, Any] = {}
        for method in METHODS:
            name, _ = ros_topic(CHANNEL_PREFIX + method)
            self._publishers[method] = node.create_publisher(RpcReqMsg, name + "Req", rpc_qos)
            self._responses[method] = node.create_subscription(RpcRespMsg, name + "Resp", self._on_response, rpc_qos)
        self._frame_subscriptions: dict[str, Any] = {}
        self.controller = AudioSessionController(store, self._call, self._service_ready, self._subscribe)
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, name="audio-session", daemon=True)
        self._thread.start()

    # ---- RPC --------------------------------------------------------------------------------

    def _service_ready(self) -> bool:
        """Every channel's request reader and response writer is matched (otherwise a request is lost)."""
        return all(self._publishers[m].get_subscription_count() > 0 and self._responses[m].get_publisher_count() > 0
                   for m in METHODS)

    def _call(self, method: str, body: dict, timeout: float) -> dict:
        key = str(uuid.uuid4())
        entry: list[Any] = [threading.Event(), None]
        with self._lock:
            self._pending[key] = entry
        msg = self._req_type()
        msg.uuid = key
        msg.header = request_header()
        msg.body = json.dumps(body)
        try:
            self._publishers[method].publish(msg)
            if not entry[0].wait(timeout):
                raise AudioCallError(method, RC_TIMEOUT, f"no reply within {timeout:.1f} s")
        finally:
            with self._lock:
                self._pending.pop(key, None)
        return parse_reply(method, entry[1].header, entry[1].body)

    def _on_response(self, msg: Any) -> None:
        with self._lock:
            entry = self._pending.get(msg.uuid)
        if entry is not None:  # replies to other clients share the topic
            entry[1] = msg
            entry[0].set()

    # ---- frames -------------------------------------------------------------------------------

    def _subscribe(self, dds_topic: str) -> None:
        if dds_topic in self._frame_subscriptions:
            return
        name, verbatim = ros_topic(dds_topic)
        qos = self._qos_type(**self._frame_qos_args, avoid_ros_namespace_conventions=verbatim)
        self._frame_subscriptions[dds_topic] = self._node.create_subscription(self._frame_type, name, self._on_frame, qos)
        logger.info("audio: subscribed to %s (%s)", name, dds_topic)

    def _on_frame(self, msg: Any) -> None:
        try:
            pcm = msg.raw_pcm
            data = pcm.tobytes() if hasattr(pcm, "tobytes") else b"".join(int(s).to_bytes(2, "little", signed=True) for s in pcm)
            if sys.byteorder == "big" and hasattr(pcm, "tobytes"):
                swapped = type(pcm)(pcm.typecode, pcm)
                swapped.byteswap()
                data = swapped.tobytes()
            h = msg.header
            self.controller.on_frame(int(h.session_type), int(h.session_id), h.client_id, bool(msg.raw_valid),
                                     int(msg.raw_sample_rate_hz), max(1, int(msg.raw_channels)), pcm, data)
        except Exception:  # noqa: BLE001 - a malformed frame must not stop the executor
            logger.exception("audio: cannot read a capture frame")

    # ---- lifecycle ----------------------------------------------------------------------------

    def _run(self) -> None:
        while not self._stop.is_set():
            try:
                self.controller.step()
            except Exception:  # noqa: BLE001 - keep the worker alive
                logger.exception("audio: session step failed")
            self._stop.wait(STEP_S)

    def shutdown(self) -> None:
        """Close the session while the executor still delivers replies."""
        self._stop.set()
        self._thread.join(timeout=2.0)
        self.controller.close("Dashboard stopped")
