from glob import glob

from setuptools import setup


setup(
    name="booster_t2_sim2real",
    version="0.1.0",
    packages=["booster_t2_sim2real"],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]),
        ("share/booster_t2_sim2real", ["package.xml"]),
        ("share/booster_t2_sim2real/launch", glob("launch/*.launch.py")),
    ],
    entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},
)
