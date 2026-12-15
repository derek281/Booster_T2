# Sim-to-Real setup.py source laboratory

Setuptools turns the declared console names into installed executable wrappers. The ROS package manifest, setup metadata and the installed ament index determine whether the active overlay can resolve them.

[Original source](../../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py).

```python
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
```

Read each key/value in order. The package name and version label the distribution. The packages argument lists Python content to install. Data files register the ament package marker and package manifest in the share tree. The console_scripts value names the capture and stationary scan wrappers and their main callables. Reading setup.py is an inspection step. Running an installed wrapper imports a module and eventually constructs its node.

Use `ros2 pkg executables booster_t2_sim2real` to see which wrappers the current environment resolves. Then inspect the module source to distinguish observation capture from the simulated head scan.
