#include <memory>
#include <set>
#include <string>
#include "rclcpp/rclcpp.hpp"
#include "booster_interface/srv/rpc_service.hpp"
#include "booster/robot/channel/channel_factory.hpp"
#include "booster/robot/b1/b1_loco_client.hpp"
#include "booster_t2_ros_bridge/action_payloads.hpp"

// Local ROS domain -> official SDK DDS domain. Only catalog APIs are exposed.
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
    }
private:
    booster::robot::b1::B1LocoClient client_;
    rclcpp::Service<booster_interface::srv::RpcService>::SharedPtr service_;
};
int main(int argc, char** argv) {
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ActionsNode>());
    rclcpp::shutdown();
    return 0;
}
