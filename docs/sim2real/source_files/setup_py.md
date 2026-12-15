# setup.py

**Current workspace source**

Path: Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py

[Open source](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py)

## Original lines

```python
   1  from glob import glob
   2  
   3  from setuptools import setup
   4  
   5  
   6  setup(
   7      name="booster_t2_sim2real",
   8      version="0.1.0",
   9      packages=["booster_t2_sim2real"],
  10      data_files=[
  11          ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]),
  12          ("share/booster_t2_sim2real", ["package.xml"]),
  13          ("share/booster_t2_sim2real/launch", glob("launch/*.launch.py")),
  14      ],
  15      entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},
  16  )
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | from glob import glob | Import | Loads the module and binds names via from glob import glob | — | Module dependency | Module / file scope |
| 2 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 3 | from setuptools import setup | Import | Loads the module and binds names via from setuptools import setup | — | Module dependency | Module / file scope |
| 4 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 5 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 6 | setup( | API call | Invokes setup with the configured arguments | — | setup | Module / file scope |
| 7 |     name="booster_t2_sim2real", | Statement or continuation | Contributes name="booster_t2_sim2real", to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 8 |     version="0.1.0", | Statement or continuation | Contributes version="0.1.0", to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 9 |     packages=["booster_t2_sim2real"], | Statement or continuation | Contributes packages=["booster_t2_sim2real"], to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 10 |     data_files=[ | Statement or continuation | Contributes data_files=[ to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 11 |         ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]), | Statement or continuation | Contributes ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 12 |         ("share/booster_t2_sim2real", ["package.xml"]), | Statement or continuation | Contributes ("share/booster_t2_sim2real", ["package.xml"]), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 13 |         ("share/booster_t2_sim2real/launch", glob("launch/*.launch.py")), | API call | Invokes glob with 'launch/*.launch.py' | — | glob | Module / file scope |
| 14 |     ], | Statement or continuation | Contributes ], to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 15 |     entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']}, | Statement or continuation | Contributes entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']}, to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 16 | ) | Statement or continuation | Contributes ) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
