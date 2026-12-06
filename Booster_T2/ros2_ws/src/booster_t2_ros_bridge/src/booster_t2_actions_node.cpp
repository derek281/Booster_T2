#include <atomic>
#include <chrono>
#include <memory>
#include <set>
#include <string>
#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/battery_state.hpp"
#include "booster_interface/srv/rpc_service.hpp"
#include "booster/idl/b1/BatteryState.h"
#include "booster/robot/channel/channel_factory.hpp"
#include "booster/robot/channel/channel_subscriber.hpp"
#include "booster/robot/b1/b1_loco_client.hpp"
#include "booster_t2_ros_bridge/action_payloads.hpp"
#include "booster_t2_ros_bridge/battery.hpp"

// Local ROS domain -> official SDK DDS domain. Only catalog APIs are exposed.
// Also relays the SDK's battery (rt/battery_state, read-only) as sensor_msgs/BatteryState for the dashboard.
class ActionsNode : public rclcpp::Node {
public:
    ActionsNode() : Node("booster_t2_actions") {
        const auto iface = declare_parameter<std::string>("sdk_network_interface", "eth0");
        const auto domain = declare_parameter<int>("sdk_domain_id", 0);
        booster::robot::ChannelFactory::Instance()->Init(domain, iface);
        client_.Init();
        service_ = create_service<booster_interface::srv::RpcService>(
            "/booster_t2/actions/rpc", [this](
                const std::shared_ptr<booster_interface::srv::RpcService::Request> req,
                std::shared_ptr<booster_interface::srv::RpcService::Response> res) {
                // Unsupported/model-dependent APIs and low-level control are excluded.
                static const std::set<int64_t> allowed = {
                    2000, 2004, 2005, 2007, 2008, 2010, 2013, 2015, 2025, 2029, 2047, 2050
                };
                if (!allowed.count(req->msg.api_id)) {
                    res->msg.status = 400;
                    res->msg.body = "API is not in the T2 motion catalog";
                    return;
                }
                try {
                    if (!booster_t2_ros_bridge::valid_action_payload(req->msg.api_id, req->msg.body)) {
                        res->msg.status = 400;
                        res->msg.body = "Payload does not match an approved T2 action";
                        return;
                    }
                    booster::robot::Response response;
                    res->msg.status = client_.SendApiRequestWithResponse(
                        static_cast<booster::robot::b1::LocoApiId>(req->msg.api_id), req->msg.body, response);
                    res->msg.body = response.GetBody();
                    RCLCPP_INFO(get_logger(), "Motion API %ld: SDK rc=%ld", req->msg.api_id, res->msg.status);
                } catch (const std::exception& e) {
                    res->msg.status = 500;
                    res->msg.body = e.what();
                }
            });
        RCLCPP_INFO(get_logger(), "Motion SDK bridge ready: interface=%s SDK domain=%ld", iface.c_str(), domain);
        start_battery_relay();
    }
private:
    // Read-only relay: SDK rt/battery_state -> ROS battery topic, at most kBatteryMaxHz.
    static constexpr double kBatteryMaxHz = 5.0;
    void start_battery_relay() {
        const auto topic = declare_parameter<std::string>("battery_topic", "/booster_t2/battery_state");
        battery_pub_ = create_publisher<sensor_msgs::msg::BatteryState>(topic, 10);
        battery_sub_ = std::make_unique<booster::robot::ChannelSubscriber<booster_interface::msg::BatteryState>>(
            "rt/battery_state", [this](const void* raw) {
                const auto now_ns = std::chrono::steady_clock::now().time_since_epoch().count();
                const auto min_gap_ns = static_cast<int64_t>(1e9 / kBatteryMaxHz);
                if (now_ns - last_battery_ns_.load() < min_gap_ns) return;
                last_battery_ns_.store(now_ns);
                const auto* bat = static_cast<const booster_interface::msg::BatteryState*>(raw);
                auto msg = booster_t2_ros_bridge::battery_to_ros(bat->voltage(), bat->current(), bat->soc());
                msg.header.stamp = now();
                battery_pub_->publish(msg);
                if (!battery_seen_.exchange(true)) {
                    RCLCPP_INFO(get_logger(), "Battery relay: first rt/battery_state (soc %.1f %%, %.2f V)", bat->soc(), bat->voltage());
                }
            });
        battery_sub_->InitChannel();
        RCLCPP_INFO(get_logger(), "Battery relay: SDK rt/battery_state -> %s", topic.c_str());
    }
    rclcpp::Publisher<sensor_msgs::msg::BatteryState>::SharedPtr battery_pub_;
    std::unique_ptr<booster::robot::ChannelSubscriber<booster_interface::msg::BatteryState>> battery_sub_;
    std::atomic<int64_t> last_battery_ns_{0};
    std::atomic<bool> battery_seen_{false};
    booster::robot::b1::B1LocoClient client_;
    rclcpp::Service<booster_interface::srv::RpcService>::SharedPtr service_;
};
int main(int argc, char** argv) {
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ActionsNode>());
    rclcpp::shutdown();
    return 0;
}
