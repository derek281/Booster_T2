from glob import glob

from setuptools import setup


setup(
    name="booster_t2_native_adapter",
    version="0.1.0",
    packages=["booster_t2_native_adapter"],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/booster_t2_native_adapter"]),
        ("share/booster_t2_native_adapter", ["package.xml"]),
        ("share/booster_t2_native_adapter/launch", glob("launch/*.launch.py")),
    ],
    entry_points={"console_scripts": ['input_monitor = booster_t2_native_adapter.input_monitor:main']},
)
