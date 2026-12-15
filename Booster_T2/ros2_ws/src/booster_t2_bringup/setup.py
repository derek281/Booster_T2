from glob import glob

from setuptools import setup


setup(
    name="booster_t2_bringup",
    version="0.1.0",
    packages=["booster_t2_bringup"],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/booster_t2_bringup"]),
        ("share/booster_t2_bringup", ["package.xml"]),
        ("share/booster_t2_bringup/launch", glob("launch/*.launch.py")),
    ],
    entry_points={"console_scripts": []},
)
