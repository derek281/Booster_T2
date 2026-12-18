from glob import glob
from pathlib import Path
from setuptools import setup

package_name = "booster_t2_slam"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        (
            "share/ament_index/resource_index/packages",
            ["resource/" + package_name],
        ),
        (
            "share/" + package_name,
            ["package.xml"],
        ),
        (
            "share/" + package_name + "/launch",
            glob("launch/*.launch.py"),
        ),
        ("share/" + package_name + "/worlds", glob("worlds/*.sdf")),
        ("share/" + package_name + "/config", glob("config/*")),
        *[
            (f"share/{package_name}/{folder}", sorted(glob(f"{folder}/*")))
            for folder in sorted(Path("models").iterdir())
            if folder.is_dir()
        ],
    ],
    entry_points={
        "console_scripts": [
            "physical_frontier = booster_t2_slam.physical_frontier:main",
            "native_body_odometry = booster_t2_slam.native_body_odometry:main",
            "physical_dashboard = booster_t2_slam.physical_dashboard:main",
            "autonomy_permit = booster_t2_slam.autonomy_permit:main",
            "sim_depth_filter = booster_t2_slam.sim_depth_filter:main",
            "sim_cart_pose = booster_t2_slam.sim_cart_pose:main",
            "cart_keyboard = booster_t2_slam.cart_keyboard:main",
            "validate_slam = booster_t2_slam.validate_slam:main",
            "benchmark_slam = booster_t2_slam.benchmark_slam:main",
            "gazebo_camera_route = booster_t2_slam.gazebo_camera_route:main",
            "gazebo_corridor_mission = booster_t2_slam.gazebo_corridor_mission:main",
            "gazebo_corridor_odometry = booster_t2_slam.gazebo_corridor_odometry:main",
            "gazebo_path_follower = booster_t2_slam.gazebo_path_follower:main",
            "corridor_apriltags = booster_t2_slam.corridor_apriltags:main",
            "rgbd_navigation_goal = booster_t2_slam.rgbd_navigation_goal:main",
            "rgbd_playback_node = booster_t2_slam.rgbd_playback_node:main",
        ],
    },
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Robot Development Team",
    maintainer_email="robot-development-team@example.com",
    description="Booster T2 RGB-D Visual SLAM",
    license="Apache-2.0",
)
