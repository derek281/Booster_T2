from glob import glob

from setuptools import setup


package = 'booster_t2_retarget'
setup(
    name=package,
    version='0.1.0',
    packages=[package],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package]),
        ('share/' + package, ['package.xml']),
        ('share/' + package + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    entry_points={
        'console_scripts': [
            'bvh_retarget_node = booster_t2_retarget.bvh_retarget_node:main',
            'bvh_batch = booster_t2_retarget.batch:main',
            't2_trajectory = booster_t2_retarget.trajectory:main',
            'live_pose_viewer = booster_t2_retarget.live_pose_viewer:main',
        ],
    },
)
