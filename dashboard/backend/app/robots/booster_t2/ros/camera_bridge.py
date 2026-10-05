"""Read-only subscriptions to the robot's camera image topics (Teleop camera panels).

``RosManager`` discovers the image topics on the ROS 2 graph and calls
``subscribe`` once per stream. sensor_msgs/CompressedImage is relayed
unchanged (every frame); sensor_msgs/Image is relayed as pixel bytes at most
``MAX_RAW_HZ`` times per second (the browser draws it). Every message is
counted for the frame rate. No image is processed here, and a malformed
message is recorded on its stream and never stops the executor.
"""

from __future__ import annotations

from typing import Any, Callable

from app.robots.booster_t2.cameras import CameraSpec, CameraStore, compressed_frame, raw_frame


class CameraBridge:
    def __init__(self, node: Any, store: CameraStore) -> None:
        # Imported lazily: requires a sourced ROS 2 environment.
        from rclpy.qos import qos_profile_sensor_data
        from sensor_msgs.msg import CompressedImage, Image

        self._node = node
        self._store = store
        self._qos = qos_profile_sensor_data
        self._types = {True: CompressedImage, False: Image}
        self._subscriptions: list[Any] = []

    def subscribe(self, spec: CameraSpec) -> None:
        convert = compressed_frame if spec.compressed else raw_frame
        callback = self._relay(self._store, spec, convert, every_frame=spec.compressed)
        # Sensor-data QoS (best effort) matches reliable and best-effort publishers.
        self._subscriptions.append(self._node.create_subscription(self._types[spec.compressed], spec.topic, callback, self._qos))

    @staticmethod
    def _relay(store: CameraStore, spec: CameraSpec, convert: Callable[[Any], dict], every_frame: bool) -> Callable[[Any], None]:
        def on_msg(msg: Any) -> None:
            if not store.arrival(spec.key) and not every_frame:
                return
            try:
                store.put(spec.key, convert(msg))
            except Exception as exc:  # noqa: BLE001 - malformed message must not kill the executor
                store.fail(spec.key, f"Cannot show frames from {spec.topic}: {exc}")

        return on_msg
