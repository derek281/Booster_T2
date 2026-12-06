from glob import glob
from setuptools import find_packages, setup

package_name = 'booster_t2_perception'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/' + package_name + '/launch',
            glob('launch/*.launch.py'),
        ),
        (
            'share/' + package_name + '/config',
            glob('config/*.yaml'),
        ),
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            'share/' + package_name,
            ['package.xml'],
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='member1',
    maintainer_email='SG@example.com',
    description='Booster T2 robot perception development package',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'yolo_node = booster_t2_perception.yolo_node:main',
            'fake_camera_node = booster_t2_perception.fake_camera_node:main',
            'extended_camera_node = booster_t2_perception.extended_camera_node:main',
            'opencv_perception_node = booster_t2_perception.opencv_perception_node:main',
            'ocr_node = booster_t2_perception.ocr_node:main',
        ],
    },
)
