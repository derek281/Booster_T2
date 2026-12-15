# setup.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | from glob import glob | Loads dependency and binds names | module |
| 2 |  | Separator | module |
| 3 | from setuptools import setup | Loads dependency and binds names | module |
| 4 |  | Separator | module |
| 5 |  | Separator | module |
| 6 | package = 'booster_t2_retarget' | Assigns from 'booster_t2_retarget' | module |
| 7 | setup( | Invokes setup | module |
| 8 |     name=package, | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 9 |     version='0.1.0', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 10 |     packages=[package], | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 11 |     data_files=[ | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 12 |         ('share/ament_index/resource_index/packages', ['resource/' + package]), | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 13 |         ('share/' + package, ['package.xml']), | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 14 |         ('share/' + package + '/launch', glob('launch/*.launch.py')), | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 15 |     ], | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 16 |     install_requires=['setuptools'], | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 17 |     entry_points={ | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 18 |         'console_scripts': [ | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 19 |             'bvh_retarget_node = booster_t2_retarget.bvh_retarget_node:main', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 20 |             'bvh_batch = booster_t2_retarget.batch:main', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 21 |             'live_pose_viewer = booster_t2_retarget.live_pose_viewer:main', | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 22 |         ], | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 23 |     }, | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 24 | ) | Continuing expression, declaration or block. Inspect adjoining lines. | module |
