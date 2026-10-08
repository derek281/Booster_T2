"""RTAB-Map mapping of the Booster T2 (Navigation page): the ROS 2 side.

Started by the dashboard backend (``app/services/mapping_runtime.py``) with
``ros2 launch mapping/t2_rtabmap.launch.py``, and stopped when mapping stops:
nothing here runs while the Navigation page is not mapping.

    head colour + depth --rgbd_sync--> rgbd_image --rgbd_odometry (+ IMU)--> odom
                                                  --rtabmap (+ IMU)--------> map, info, mapPath
    /low_state (IMU, joints) --t2_mapping_node--> IMU (when the robot has no /imu/data),
                                                  head camera TF (when the robot's /tf lacks it),
                                                  ground frame under the trunk, status JSON

Only the standard library is used outside the ROS node, so the backend's tests
import ``mapping.kinematics`` and ``mapping.planning`` without ROS 2.
"""
