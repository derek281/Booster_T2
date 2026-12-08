from glob import glob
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
    ],
    entry_points={
        "console_scripts": [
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
