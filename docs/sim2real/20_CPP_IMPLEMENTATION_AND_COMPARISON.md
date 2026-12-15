# C++ implementation and comparison

Use Python for files, calibration checks and ROS-facing educational prototypes. Retain the existing C++ SDK bridge for manufacturer calls. A separate field C++ replacement would duplicate tested interfaces and is not proposed. This optional C++ classroom node subscribes to fixture state and candidate requests and reports a mock decision on a private status topic. It never forwards motion.

```cpp
#include <cmath>
#include <cstdint>
#include <memory>
#include <string>

#include <geometry_msgs/msg/twist_stamped.hpp>
#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/joint_state.hpp>
#include <std_msgs/msg/string.hpp>

class MockAuditNode final : public rclcpp::Node {
public:
    MockAuditNode() : Node("cpp_sim2real_mock_audit") {
        state_ = create_subscription<sensor_msgs::msg::JointState>(
            "~/fixture_joint_states", rclcpp::SensorDataQoS(),
            [this](const sensor_msgs::msg::JointState::ConstSharedPtr msg) {
                latest_stamp_ = 0;
                if (msg->name.size() == 1 && msg->name.front() == "fixture_joint" &&
                    msg->position.size() == 1 && std::isfinite(msg->position.front())) {
                    const auto stamp = to_ns(msg->header.stamp);
                    if (fresh(stamp, get_clock()->now().nanoseconds())) {
                        latest_stamp_ = stamp;
                    }
                }
            });
        status_ = create_publisher<std_msgs::msg::String>("~/status", 10);
        candidate_ = create_subscription<geometry_msgs::msg::TwistStamped>(
            "~/fixture_candidate", 1,
            [this](const geometry_msgs::msg::TwistStamped::ConstSharedPtr msg) {
                const auto now = get_clock()->now().nanoseconds();
                const auto& twist = msg->twist;
                const bool valid = fresh(latest_stamp_, now) && fresh(to_ns(msg->header.stamp), now) &&
                    bounded(twist.linear.x, .15) && bounded(twist.linear.y, .10) &&
                    bounded(twist.angular.z, .25);
                std_msgs::msg::String status;
                status.data = valid ? "valid mock candidate" : "missing, stale or invalid fixture";
                status_->publish(status);
            });
    }

private:
    static std::int64_t to_ns(const builtin_interfaces::msg::Time& stamp) {
        return static_cast<std::int64_t>(stamp.sec) * 1000000000LL + stamp.nanosec;
    }

    static bool fresh(std::int64_t stamp, std::int64_t now) {
        return stamp > 0 && stamp <= now && now - stamp <= 250000000;
    }

    static bool bounded(double value, double limit) {
        return std::isfinite(value) && std::abs(value) <= limit;
    }

    std::int64_t latest_stamp_{0};
    rclcpp::Subscription<sensor_msgs::msg::JointState>::SharedPtr state_;
    rclcpp::Subscription<geometry_msgs::msg::TwistStamped>::SharedPtr candidate_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr status_;
};

int main(int argc, char** argv) {
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<MockAuditNode>());
    rclcpp::shutdown();
    return 0;
}
```

Save this example as `cpp_mock_audit.cpp` in a separate tutorial workspace if implementing it later. Example ament CMake target:

```cmake
cmake_minimum_required(VERSION 3.16)
project(sim2real_mock_cpp)
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(std_msgs REQUIRED)
add_executable(cpp_mock_audit cpp_mock_audit.cpp)
target_compile_features(cpp_mock_audit PRIVATE cxx_std_17)
ament_target_dependencies(cpp_mock_audit rclcpp sensor_msgs geometry_msgs std_msgs)
install(TARGETS cpp_mock_audit DESTINATION lib/${PROJECT_NAME})
ament_package()
```

Its package manifest needs `ament_cmake` as build tool and the four `find_package` ROS dependencies. The sample uses a single default executor. Shared pointers preserve subscription/publisher lifetimes; callback messages are borrowed through const shared pointers; the node member caches a timestamp. Integer nanoseconds avoid a double timestamp scale conversion. The validation checks include finite floats, rate-independent source age and range. This small C++ comparison reports only and does not duplicate the Python mock's authorization state machine.

| Concern | Python | C++ |
| --- | --- | --- |
| Learning and iteration | Simple tests and JSON inspection | More build and type declarations |
| Vendor API here | Existing project primarily exposes vendor SDK integration in C++ | Links the vendor SDK ABI in the existing bridge |
| Timing | Interpreter and executor scheduling still matter | Removes interpreter overhead, but synchronous SDK calls and executor delays still matter |
| Inference | Convenient simulator policy stack | Requires an explicitly compatible runtime and validated observation layout |
| ARM64 | Python ABI and wheel qualification | Native compiler, ABI and DDS library qualification |
