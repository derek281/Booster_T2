cmake_minimum_required(VERSION 3.8)
project(booster_msgs)

# ROS 2 definitions of the Booster SDK's own DDS types (booster_msgs::msg::dds_::*,
# booster_msgs::audio::dds_::*), so ROS 2 nodes can talk to the robot's audio
# service exactly like libbooster_robotics_sdk.a does. See README.md.
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# The audio types live in the IDL module booster_msgs::audio (not ::msg), which
# only the .idl route preserves. rosidl_generator_rs (if installed) accepts
# msg/srv/action folders only, and Rust bindings are not needed here.
list(FILTER AMENT_EXTENSIONS_rosidl_generate_idl_interfaces EXCLUDE REGEX "rosidl_generator_rs")

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/RpcReqMsg.msg"
  "msg/RpcRespMsg.msg"
  "audio/AudioTopicHeader.idl"
  "audio/AudioCaptureFrameTopic.idl"
)

ament_export_dependencies(rosidl_default_runtime)
ament_package()
