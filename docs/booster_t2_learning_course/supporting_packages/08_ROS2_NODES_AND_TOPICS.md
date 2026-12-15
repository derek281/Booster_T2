# Interfaces, bringup and SDK bridge · Ros2 Nodes And Topics

These are line-numbered endpoint or parameter registration candidates. Follow multiline calls and profiles in source. A declaration can be inactive at runtime.

| Source | Line | Declaration |
|---|---:|---|
| [booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | 21 | `const auto iface = declare_parameter<std::string>("sdk_network_interface", "eth0");` |
| [booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | 22 | `const auto domain = declare_parameter<int>("sdk_domain_id", 0);` |
| [booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | 25 | `service_ = create_service<booster_interface::srv::RpcService>(` |
| [booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | 61 | `const auto topic = declare_parameter<std::string>("battery_topic", "/booster_t2/battery_state");` |
| [booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | 62 | `battery_pub_ = create_publisher<sensor_msgs::msg::BatteryState>(topic, 10);` |
| [booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp) | 72 | `battery_pub_->publish(msg);` |
| [booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | 32 | `declare_parameter<int>(` |
| [booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | 101 | `create_publisher<` |
| [booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | 108 | `create_publisher<` |
| [booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | 115 | `create_service<` |
| [booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | 164 | `status_publisher_->publish(` |
| [booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp) | 178 | `capabilities_publisher_->publish(` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 38 | `declare_parameter<int>(` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 43 | `declare_parameter<bool>(` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 49 | `declare_parameter<bool>(` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 56 | `declare_parameter<int>(` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 62 | `declare_parameter<std::string>(` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 209 | `create_subscription<` |
| [booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) | 221 | `create_subscription<` |
| [test_bridge_contract.py](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py) | 35 | `'create_publisher',` |
| [test_bridge_contract.py](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py) | 36 | `'create_service',` |
| [test_bridge_contract.py](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py) | 91 | `if "create_subscription" in text:` |

[Full static interface index](../reference/INTERFACES_AND_SYMBOLS.md)

[Course index](../00_START_HERE.md)
