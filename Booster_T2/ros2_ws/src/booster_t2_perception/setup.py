from glob import glob
from setuptools import find_packages, setup

package_name = 'booster_t2_perception'
ocr_models = ('PP-OCRv5_mobile_det', 'PP-OCRv5_mobile_rec')
ocr_model_files = ('inference.json', 'inference.pdiparams', 'inference.yml')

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
            'share/' + package_name + '/test_images',
            glob('offline_pkg/06_TEST_IMAGES/*.jpg') + glob('offline_pkg/06_TEST_IMAGES/*.png'),
        ),
        (
            'share/' + package_name + '/test_images/ocr',
            glob('offline_pkg/06_TEST_IMAGES/ocr/*.jpg'),
        ),
        (
            'share/' + package_name + '/test_images/yolo',
            glob('offline_pkg/06_TEST_IMAGES/yolo/*.jpg'),
        ),
        (
            'share/' + package_name + '/models',
            [
                'offline_pkg/05_MODELS/yolo26m-objv1-150.pt',
                'offline_pkg/05_MODELS/yolov8n-seg.pt',
                'offline_pkg/05_MODELS/yolov8n.pt',
                'offline_pkg/05_MODELS/fastener_yoloe11s_prompts.npy',
            ],
        ),
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            'share/' + package_name,
            ['package.xml'],
        ),
    ] + [
        (
            f'share/{package_name}/models/{model}',
            [f'offline_pkg/05_MODELS/{model}/{filename}' for filename in ocr_model_files],
        )
        for model in ocr_models
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='member1',
    maintainer_email='SG@example.com',
    description='Booster T2 robot and offline perception',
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
            'image_sequence_camera_node = booster_t2_perception.image_sequence_camera_node:main',
            'image_debug_node = booster_t2_perception.image_debug_node:main',
            'face_detector_node = booster_t2_perception.face_detector_node:main',
            'face_recognition_node = booster_t2_perception.face_recognition_node:main',
            'human_pose_node = booster_t2_perception.human_pose_node:main',
            'fastener_perception_node = booster_t2_perception.fastener_perception_node:main',
            'object_detection_node = booster_t2_perception.object_detection_node:main',
            'yolo_segmentation_node = booster_t2_perception.yolo_segmentation_node:main',
            'perception_fusion_node = booster_t2_perception.perception_fusion_node:main',
            'perception_runtime_manager_node = booster_t2_perception.perception_runtime_manager_node:main',
            'debug_image_saver_node = booster_t2_perception.debug_image_saver_node:main',
            'objects_json_saver_node = booster_t2_perception.objects_json_saver_node:main',
            'save_segmentation_image_once = booster_t2_perception.save_segmentation_image_once:main',
        ],
    },
)
