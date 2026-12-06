from pathlib import Path
import math
import time

import cv2
import numpy as np
import rclpy

from .fake_camera_node import FakeCameraNode


class ExtendedCameraNode(FakeCameraNode):

    IMAGE_EXTENSIONS = {
        ".jpg", ".jpeg", ".png", ".bmp", ".webp"
    }

    def __init__(self):

        super().__init__()

        self.declare_parameter("mode", "synthetic")
        self.declare_parameter("source", "")
        self.declare_parameter("width", 640)
        self.declare_parameter("height", 480)
        self.declare_parameter("sequence_interval", 3.0)

        self.mode = self.get_parameter("mode").value
        self.source = self.get_parameter("source").value
        self.width = self.get_parameter("width").value
        self.height = self.get_parameter("height").value

        self.sequence_interval = self.get_parameter(
            "sequence_interval"
        ).value

        self.static_image = None
        self.sequence_images = []
        self.sequence_paths = []
        self.sequence_index = -1

        self.video = None
        self.video_fps = 0.0
        self.video_frame_count = 0
        self.video_index = -1
        self.video_image = None

        if self.width <= 0 or self.height <= 0:
            raise ValueError("Invalid image dimensions")

        if not math.isfinite(self.fps) or self.fps <= 0:
            raise ValueError("Invalid publishing frequency")

        if (
            not math.isfinite(self.sequence_interval)
            or self.sequence_interval <= 0
        ):
            raise ValueError("Invalid sequence interval")

        if self.mode == "synthetic":

            if (self.width, self.height) != (640, 480):
                raise ValueError(
                    "Synthetic mode requires 640x480"
                )

        elif self.mode == "image":

            self.static_image = self.load_image(
                Path(self.source).expanduser()
            )

        elif self.mode == "sequence":

            self.load_sequence()

        elif self.mode == "video":

            self.open_video()

        else:

            raise ValueError(
                f"Unsupported camera mode: {self.mode}"
            )

        self.start_time = time.monotonic()

        self.get_logger().info(
            f"Camera mode: {self.mode}"
        )

        self.get_logger().info(
            f"Resolution: {self.width}x{self.height}"
        )

        self.get_logger().info(
            f"Target FPS: {self.fps}"
        )

    def load_image(self, path):

        if not path.is_file():
            raise FileNotFoundError(
                f"Image not found: {path}"
            )

        image = cv2.imread(str(path))

        if image is None:
            raise ValueError(
                f"Cannot decode image: {path}"
            )

        self.get_logger().info(
            f"Loaded image: {path.name}"
        )

        return self.resize_image(image)

    def resize_image(self, image):

        original_h, original_w = image.shape[:2]

        scale = min(
            self.width / original_w,
            self.height / original_h
        )

        new_w = max(1, int(original_w * scale))
        new_h = max(1, int(original_h * scale))

        interpolation = (
            cv2.INTER_AREA
            if scale < 1.0
            else cv2.INTER_LINEAR
        )

        resized = cv2.resize(
            image,
            (new_w, new_h),
            interpolation=interpolation
        )

        canvas = np.full(
            (self.height, self.width, 3),
            114,
            dtype=np.uint8
        )

        x = (self.width - new_w) // 2
        y = (self.height - new_h) // 2

        canvas[
            y:y + new_h,
            x:x + new_w
        ] = resized

        return canvas

    def load_sequence(self):

        directory = Path(self.source).expanduser()

        if not directory.is_dir():
            raise NotADirectoryError(
                f"Invalid image directory: {directory}"
            )

        paths = sorted(
            path for path in directory.iterdir()
            if path.is_file()
            and path.suffix.lower() in self.IMAGE_EXTENSIONS
        )

        for path in paths:

            try:

                image = self.load_image(path)

                self.sequence_images.append(image)
                self.sequence_paths.append(path)

            except (ValueError, OSError) as error:

                self.get_logger().warning(str(error))

        if not self.sequence_images:
            raise RuntimeError(
                "No valid images in sequence directory"
            )

        self.get_logger().info(
            f"Sequence images: {len(self.sequence_images)}"
        )

        self.get_logger().info(
            f"Seconds per image: {self.sequence_interval}"
        )

    def generate_sequence_frame(self):

        elapsed = time.monotonic() - self.start_time

        index = (
            int(elapsed / self.sequence_interval)
            % len(self.sequence_images)
        )

        if index != self.sequence_index:

            self.sequence_index = index

            self.get_logger().info(
                f"Sequence image: "
                f"{self.sequence_paths[index].name}"
            )

        return self.sequence_images[index].copy()

    def open_video(self):

        path = Path(self.source).expanduser()

        if not path.is_file():
            raise FileNotFoundError(
                f"Video not found: {path}"
            )

        self.video = cv2.VideoCapture(str(path))

        try:

            if not self.video.isOpened():
                raise RuntimeError(
                    f"Cannot open video: {path}"
                )

            self.video_fps = self.video.get(
                cv2.CAP_PROP_FPS
            )

            frame_count = self.video.get(
                cv2.CAP_PROP_FRAME_COUNT
            )

            if (
                not math.isfinite(self.video_fps)
                or self.video_fps <= 0
                or not math.isfinite(frame_count)
                or frame_count < 1
            ):
                raise RuntimeError(
                    "Invalid video metadata"
                )

            self.video_frame_count = int(frame_count)

            success, frame = self.video.read()

            if not success:
                raise RuntimeError(
                    "Cannot decode first video frame"
                )

            self.video_image = self.resize_image(frame)
            self.video_index = 0

        except Exception:

            self.video.release()
            self.video = None
            raise

        self.get_logger().info(
            f"Video FPS: {self.video_fps:.2f}"
        )

        self.get_logger().info(
            f"Video frames: {self.video_frame_count}"
        )

    def generate_video_frame(self):

        elapsed = time.monotonic() - self.start_time

        target_index = (
            int(elapsed * self.video_fps)
            % self.video_frame_count
        )

        if target_index == self.video_index:
            return self.video_image.copy()

        if target_index != self.video_index + 1:

            if not self.video.set(
                cv2.CAP_PROP_POS_FRAMES,
                target_index
            ):
                raise RuntimeError(
                    "Video seeking failed"
                )

        success, frame = self.video.read()

        if not success:
            raise RuntimeError(
                f"Cannot decode video frame {target_index}"
            )

        self.video_index = target_index
        self.video_image = self.resize_image(frame)

        return self.video_image.copy()

    def generate_image(self):

        if self.mode == "synthetic":
            return super().generate_image()

        if self.mode == "image":
            return self.static_image.copy()

        if self.mode == "sequence":
            return self.generate_sequence_frame()

        if self.mode == "video":
            return self.generate_video_frame()

        raise RuntimeError("Invalid camera mode")

    def destroy_node(self):

        if self.video is not None:
            self.video.release()

        return super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = None

    try:

        node = ExtendedCameraNode()
        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    except rclpy.executors.ExternalShutdownException:

        pass

    finally:

        if node is not None:
            node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
