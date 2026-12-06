"""Compatibility entry point for the humanoid camera slideshow."""

import math
import time

from booster_t2_perception.extended_camera_node import ExtendedCameraNode
from booster_t2_perception.extended_camera_node import main as run_camera
from booster_t2_perception.paths import package_share


class FakeCameraNode(ExtendedCameraNode):
    """Use the shared camera with the legacy ROS parameters and native images."""

    IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

    def __init__(self):
        super().__init__(qos=10)
        self.last_switch = self.start_time

    def publisher_parameters(self):
        fps = self.declare_parameter("publish_rate_hz", 20.0).value
        topic = self.declare_parameter("output_topic", "/camera/color/image_raw").value
        frame_id = self.declare_parameter("frame_id", "camera_color_optical_frame").value
        if not math.isfinite(fps) or fps <= 0:
            fps = 10.0
        return fps, topic, frame_id

    def configure_source(self):
        self.mode = "sequence"
        self.source = self.declare_parameter(
            "image_directory", str(package_share() / "test_images")
        ).value
        hold = self.declare_parameter("image_hold_sec", 20.0).value
        self.sequence_interval = hold if math.isfinite(hold) and hold > 0 else 20.0

    def resize_image(self, image):
        return image

    def sequence_frame_index(self):
        if self.sequence_index < 0:
            return 0

        now = time.monotonic()
        if now - self.last_switch >= self.sequence_interval:
            self.last_switch = now
            return (self.sequence_index + 1) % len(self.sequence_images)

        return self.sequence_index


def main(args=None):
    run_camera(args, node_type=FakeCameraNode)


if __name__ == "__main__":
    main()
