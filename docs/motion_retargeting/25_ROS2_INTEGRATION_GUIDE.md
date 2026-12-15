# ROS 2 interfaces

bvh_retarget_node publishes sensor_msgs/msg/JointState on /booster_t2/retarget/joint_states at its viewer playback timer while running. It accepts configured input file/dataset/library paths and a model via parameters. The batch is a console tool independent of ROS. No new service/action or physical command topic is needed for offline library generation.
