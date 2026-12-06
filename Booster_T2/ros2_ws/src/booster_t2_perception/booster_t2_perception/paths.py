"""Default paths for local perception assets."""

import os
from pathlib import Path


def package_share():
    from ament_index_python.packages import get_package_share_directory

    return Path(get_package_share_directory("booster_t2_perception"))


def perception_log_dir():
    log_dir = os.environ.get("ROS_LOG_DIR")
    if log_dir:
        return Path(log_dir).expanduser() / "perception"

    ros_home = Path(os.environ.get("ROS_HOME") or Path.home() / ".ros")
    return ros_home.expanduser() / "log/perception"


def simulation_root():
    """Find the offline project beside the robot stack."""
    configured_root = os.environ.get("BOOSTER_T2_SIM_ROOT")
    if configured_root:
        return Path(configured_root).expanduser().resolve()

    for parent in Path(__file__).resolve().parents:
        if parent.name == "ros2_ws" and (parent / "src/booster_t2_perception").is_dir():
            return parent.parents[1] / "booster_t2_sim"

    return Path.home() / "booster_t2_sim"


def fixture_image(relative_path):
    return package_share() / "test_images" / relative_path


def yolo_model():
    offline_model = simulation_root() / "02_offline/models/yolo/yolo11n.pt"
    if os.environ.get("BOOSTER_T2_SIM_ROOT") or offline_model.is_file():
        return offline_model

    source_model = Path(__file__).resolve().parents[1] / "offline_pkg/05_MODELS/yolov8n.pt"
    if source_model.is_file():
        return source_model

    return package_share() / "models/yolov8n.pt"
