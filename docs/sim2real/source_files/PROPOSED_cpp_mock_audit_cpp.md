# cpp_mock_audit.cpp

**Proposed example**

Path: proposed/cpp_mock_audit.cpp

[Full proposal and design notes](../20_CPP_IMPLEMENTATION_AND_COMPARISON.md)

## Original lines

```cpp
   1  #include <cmath>
   2  #include <cstdint>
   3  #include <memory>
   4  #include <string>
   5  
   6  #include <geometry_msgs/msg/twist_stamped.hpp>
   7  #include <rclcpp/rclcpp.hpp>
   8  #include <sensor_msgs/msg/joint_state.hpp>
   9  #include <std_msgs/msg/string.hpp>
  10  
  11  class MockAuditNode final : public rclcpp::Node {
  12  public:
  13      MockAuditNode() : Node("cpp_sim2real_mock_audit") {
  14          state_ = create_subscription<sensor_msgs::msg::JointState>(
  15              "~/fixture_joint_states", rclcpp::SensorDataQoS(),
  16              [this](const sensor_msgs::msg::JointState::ConstSharedPtr msg) {
  17                  latest_stamp_ = 0;
  18                  if (msg->name.size() == 1 && msg->name.front() == "fixture_joint" &&
  19                      msg->position.size() == 1 && std::isfinite(msg->position.front())) {
  20                      const auto stamp = to_ns(msg->header.stamp);
  21                      if (fresh(stamp, get_clock()->now().nanoseconds())) {
  22                          latest_stamp_ = stamp;
  23                      }
  24                  }
  25              });
  26          status_ = create_publisher<std_msgs::msg::String>("~/status", 10);
  27          candidate_ = create_subscription<geometry_msgs::msg::TwistStamped>(
  28              "~/fixture_candidate", 1,
  29              [this](const geometry_msgs::msg::TwistStamped::ConstSharedPtr msg) {
  30                  const auto now = get_clock()->now().nanoseconds();
  31                  const auto& twist = msg->twist;
  32                  const bool valid = fresh(latest_stamp_, now) && fresh(to_ns(msg->header.stamp), now) &&
  33                      bounded(twist.linear.x, .15) && bounded(twist.linear.y, .10) &&
  34                      bounded(twist.angular.z, .25);
  35                  std_msgs::msg::String status;
  36                  status.data = valid ? "valid mock candidate" : "missing, stale or invalid fixture";
  37                  status_->publish(status);
  38              });
  39      }
  40  
  41  private:
  42      static std::int64_t to_ns(const builtin_interfaces::msg::Time& stamp) {
  43          return static_cast<std::int64_t>(stamp.sec) * 1000000000LL + stamp.nanosec;
  44      }
  45  
  46      static bool fresh(std::int64_t stamp, std::int64_t now) {
  47          return stamp > 0 && stamp <= now && now - stamp <= 250000000;
  48      }
  49  
  50      static bool bounded(double value, double limit) {
  51          return std::isfinite(value) && std::abs(value) <= limit;
  52      }
  53  
  54      std::int64_t latest_stamp_{0};
  55      rclcpp::Subscription<sensor_msgs::msg::JointState>::SharedPtr state_;
  56      rclcpp::Subscription<geometry_msgs::msg::TwistStamped>::SharedPtr candidate_;
  57      rclcpp::Publisher<std_msgs::msg::String>::SharedPtr status_;
  58  };
  59  
  60  int main(int argc, char** argv) {
  61      rclcpp::init(argc, argv);
  62      rclcpp::spin(std::make_shared<MockAuditNode>());
  63      rclcpp::shutdown();
  64      return 0;
  65  }
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cmath&gt; | Directive/comment | #include &lt;cmath&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 2 | #include &lt;cstdint&gt; | Directive/comment | #include &lt;cstdint&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 3 | #include &lt;memory&gt; | Directive/comment | #include &lt;memory&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 4 | #include &lt;string&gt; | Directive/comment | #include &lt;string&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 5 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 6 | #include &lt;geometry_msgs/msg/twist_stamped.hpp&gt; | Directive/comment | #include &lt;geometry_msgs/msg/twist_stamped.hpp&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 7 | #include &lt;rclcpp/rclcpp.hpp&gt; | Directive/comment | #include &lt;rclcpp/rclcpp.hpp&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 8 | #include &lt;sensor_msgs/msg/joint_state.hpp&gt; | Directive/comment | #include &lt;sensor_msgs/msg/joint_state.hpp&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 9 | #include &lt;std_msgs/msg/string.hpp&gt; | Directive/comment | #include &lt;std_msgs/msg/string.hpp&gt; | — | Compiler, interpreter or reader | Module / file scope |
| 10 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 11 | class MockAuditNode final : public rclcpp::Node { | Field or declaration | class MockAuditNode final : public rclcpp::Node { | — | Owning format parser | Module / file scope |
| 12 | public: | Statement or continuation | Contributes public: to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 13 |     MockAuditNode() : Node("cpp_sim2real_mock_audit") { | Field or declaration | MockAuditNode() : Node("cpp_sim2real_mock_audit") { | — | Owning format parser | Module / file scope |
| 14 |         state_ = create_subscription&lt;sensor_msgs::msg::JointState&gt;( | Field or declaration | state_ = create_subscription&lt;sensor_msgs::msg::JointState&gt;( | — | Owning format parser | Module / file scope |
| 15 |             "~/fixture_joint_states", rclcpp::SensorDataQoS(), | Statement or continuation | Contributes "~/fixture_joint_states", rclcpp::SensorDataQoS(), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 16 |             [this](const sensor_msgs::msg::JointState::ConstSharedPtr msg) { | Statement or continuation | Contributes [this](const sensor_msgs::msg::JointState::ConstSharedPtr msg) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 17 |                 latest_stamp_ = 0; | Field or declaration | latest_stamp_ = 0; | — | Owning format parser | Module / file scope |
| 18 |                 if (msg-&gt;name.size() == 1 && msg-&gt;name.front() == "fixture_joint" && | Field or declaration | if (msg-&gt;name.size() == 1 && msg-&gt;name.front() == "fixture_joint" && | — | Owning format parser | Module / file scope |
| 19 |                     msg-&gt;position.size() == 1 && std::isfinite(msg-&gt;position.front())) { | Field or declaration | msg-&gt;position.size() == 1 && std::isfinite(msg-&gt;position.front())) { | — | Owning format parser | Module / file scope |
| 20 |                     const auto stamp = to_ns(msg-&gt;header.stamp); | Field or declaration | const auto stamp = to_ns(msg-&gt;header.stamp); | — | Owning format parser | Module / file scope |
| 21 |                     if (fresh(stamp, get_clock()-&gt;now().nanoseconds())) { | Statement or continuation | Contributes if (fresh(stamp, get_clock()-&gt;now().nanoseconds())) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 22 |                         latest_stamp_ = stamp; | Field or declaration | latest_stamp_ = stamp; | — | Owning format parser | Module / file scope |
| 23 |                     } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 24 |                 } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 25 |             }); | Statement or continuation | Contributes }); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 26 |         status_ = create_publisher&lt;std_msgs::msg::String&gt;("~/status", 10); | Field or declaration | status_ = create_publisher&lt;std_msgs::msg::String&gt;("~/status", 10); | — | Owning format parser | Module / file scope |
| 27 |         candidate_ = create_subscription&lt;geometry_msgs::msg::TwistStamped&gt;( | Field or declaration | candidate_ = create_subscription&lt;geometry_msgs::msg::TwistStamped&gt;( | — | Owning format parser | Module / file scope |
| 28 |             "~/fixture_candidate", 1, | Statement or continuation | Contributes "~/fixture_candidate", 1, to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 29 |             [this](const geometry_msgs::msg::TwistStamped::ConstSharedPtr msg) { | Statement or continuation | Contributes [this](const geometry_msgs::msg::TwistStamped::ConstSharedPtr msg) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 30 |                 const auto now = get_clock()-&gt;now().nanoseconds(); | Field or declaration | const auto now = get_clock()-&gt;now().nanoseconds(); | — | Owning format parser | Module / file scope |
| 31 |                 const auto& twist = msg-&gt;twist; | Field or declaration | const auto& twist = msg-&gt;twist; | — | Owning format parser | Module / file scope |
| 32 |                 const bool valid = fresh(latest_stamp_, now) && fresh(to_ns(msg-&gt;header.stamp), now) && | Field or declaration | const bool valid = fresh(latest_stamp_, now) && fresh(to_ns(msg-&gt;header.stamp), now) && | — | Owning format parser | Module / file scope |
| 33 |                     bounded(twist.linear.x, .15) && bounded(twist.linear.y, .10) && | Statement or continuation | Contributes bounded(twist.linear.x, .15) && bounded(twist.linear.y, .10) && to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 34 |                     bounded(twist.angular.z, .25); | Statement or continuation | Contributes bounded(twist.angular.z, .25); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 35 |                 std_msgs::msg::String status; | Statement or continuation | Contributes std_msgs::msg::String status; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 36 |                 status.data = valid ? "valid mock candidate" : "missing, stale or invalid fixture"; | Field or declaration | status.data = valid ? "valid mock candidate" : "missing, stale or invalid fixture"; | — | Owning format parser | Module / file scope |
| 37 |                 status_-&gt;publish(status); | Statement or continuation | Contributes status_-&gt;publish(status); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 38 |             }); | Statement or continuation | Contributes }); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 39 |     } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 40 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 41 | private: | Statement or continuation | Contributes private: to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 42 |     static std::int64_t to_ns(const builtin_interfaces::msg::Time& stamp) { | Statement or continuation | Contributes static std::int64_t to_ns(const builtin_interfaces::msg::Time& stamp) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 43 |         return static_cast&lt;std::int64_t&gt;(stamp.sec) * 1000000000LL + stamp.nanosec; | Statement or continuation | Contributes return static_cast&lt;std::int64_t&gt;(stamp.sec) * 1000000000LL + stamp.nanosec; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 44 |     } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 45 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 46 |     static bool fresh(std::int64_t stamp, std::int64_t now) { | Statement or continuation | Contributes static bool fresh(std::int64_t stamp, std::int64_t now) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 47 |         return stamp &gt; 0 && stamp &lt;= now && now - stamp &lt;= 250000000; | Statement or continuation | Contributes return stamp &gt; 0 && stamp &lt;= now && now - stamp &lt;= 250000000; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 48 |     } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 49 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 50 |     static bool bounded(double value, double limit) { | Statement or continuation | Contributes static bool bounded(double value, double limit) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 51 |         return std::isfinite(value) && std::abs(value) &lt;= limit; | Statement or continuation | Contributes return std::isfinite(value) && std::abs(value) &lt;= limit; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 52 |     } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 53 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 54 |     std::int64_t latest_stamp_{0}; | Statement or continuation | Contributes std::int64_t latest_stamp_{0}; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 55 |     rclcpp::Subscription&lt;sensor_msgs::msg::JointState&gt;::SharedPtr state_; | Statement or continuation | Contributes rclcpp::Subscription&lt;sensor_msgs::msg::JointState&gt;::SharedPtr state_; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 56 |     rclcpp::Subscription&lt;geometry_msgs::msg::TwistStamped&gt;::SharedPtr candidate_; | Statement or continuation | Contributes rclcpp::Subscription&lt;geometry_msgs::msg::TwistStamped&gt;::SharedPtr candidate_; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 57 |     rclcpp::Publisher&lt;std_msgs::msg::String&gt;::SharedPtr status_; | Statement or continuation | Contributes rclcpp::Publisher&lt;std_msgs::msg::String&gt;::SharedPtr status_; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 58 | }; | Statement or continuation | Contributes }; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 59 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 60 | int main(int argc, char** argv) { | Statement or continuation | Contributes int main(int argc, char** argv) { to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 61 |     rclcpp::init(argc, argv); | Statement or continuation | Contributes rclcpp::init(argc, argv); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 62 |     rclcpp::spin(std::make_shared&lt;MockAuditNode&gt;()); | Statement or continuation | Contributes rclcpp::spin(std::make_shared&lt;MockAuditNode&gt;()); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 63 |     rclcpp::shutdown(); | Statement or continuation | Contributes rclcpp::shutdown(); to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 64 |     return 0; | Statement or continuation | Contributes return 0; to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 65 | } | Statement or continuation | Contributes } to the enclosing expression or block | — | Adjacent lines | Module / file scope |
