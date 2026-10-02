#include <chrono>
#include <cstdint>
#include <functional>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
#include "std_srvs/srv/trigger.hpp"

#include "booster_t2/booster_t2_wrapper.hpp"
#include "booster_t2/booster_t2_wrapper_formatter.hpp"


using namespace std::chrono_literals;


namespace booster_t2_ros_bridge
{


class BoosterT2BridgeNode final
    : public rclcpp::Node
{

public:

    BoosterT2BridgeNode()
        : Node("booster_t2_bridge")
    {
        publish_period_ms_ =
            declare_parameter<int>(
                "publish_period_ms",
                500);


        if(publish_period_ms_ < 100)
        {
            publish_period_ms_ =
                100;
        }


        /*
         * Section 34 is intentionally status-only.
         *
         * The wrapper is initialized without a physical robot
         * execution backend.
         */
        if(
            !wrapper_.Initialize(
                "ros2-status-bridge"))
        {
            throw std::runtime_error(
                "failed to initialize BoosterT2Wrapper");
        }


        booster_t2::WrapperCapabilities capabilities;

        capabilities.read_only_state =
            true;

        /*
         * Command capabilities are deliberately FALSE here.
         *
         * Section 34 does not expose motion/action ingress.
         */
        capabilities.posture =
            false;

        capabilities.locomotion =
            false;

        capabilities.builtin_action =
            false;

        capabilities.head =
            false;

        capabilities.gripper =
            false;

        capabilities.dexterous_hand =
            false;


        wrapper_.SetCapabilities(
            capabilities);


        /*
         * Execution remains disabled for the entire
         * Section 34 bridge.
         */
        wrapper_.SetExecutionEnabled(
            false);


        status_publisher_ =
            create_publisher<
                std_msgs::msg::String>(
                    "/booster_t2/bridge/status",
                    10);


        capabilities_publisher_ =
            create_publisher<
                std_msgs::msg::String>(
                    "/booster_t2/bridge/capabilities",
                    10);


        status_service_ =
            create_service<
                std_srvs::srv::Trigger>(
                    "/booster_t2/bridge/get_status",
                    std::bind(
                        &BoosterT2BridgeNode::
                            HandleGetStatus,
                        this,
                        std::placeholders::_1,
                        std::placeholders::_2));


        timer_ =
            create_wall_timer(
                std::chrono::milliseconds(
                    publish_period_ms_),
                std::bind(
                    &BoosterT2BridgeNode::
                        PublishStatus,
                    this));


        RCLCPP_INFO(
            get_logger(),
            "Booster T2 ROS 2 status bridge started");


        RCLCPP_INFO(
            get_logger(),
            "robot command authority: NONE");


        RCLCPP_INFO(
            get_logger(),
            "execution enabled: false");
    }


private:

    void PublishStatus()
    {
        std_msgs::msg::String status_message;

        status_message.data =
            booster_t2::BoosterT2WrapperFormatter::
                FormatStatus(
                    wrapper_.Status());


        status_publisher_->publish(
            status_message);


        std_msgs::msg::String
            capabilities_message;


        capabilities_message.data =
            booster_t2::BoosterT2WrapperFormatter::
                FormatCapabilities(
                    wrapper_.Capabilities());


        capabilities_publisher_->publish(
            capabilities_message);
    }


    void HandleGetStatus(
        const std::shared_ptr<
            std_srvs::srv::Trigger::Request>,
        std::shared_ptr<
            std_srvs::srv::Trigger::Response>
            response
    )
    {
        response->success =
            true;


        response->message =
            booster_t2::BoosterT2WrapperFormatter::
                FormatStatus(
                    wrapper_.Status());
    }


    booster_t2::BoosterT2Wrapper
        wrapper_;


    int publish_period_ms_ =
        500;


    rclcpp::Publisher<
        std_msgs::msg::String>::SharedPtr
        status_publisher_;


    rclcpp::Publisher<
        std_msgs::msg::String>::SharedPtr
        capabilities_publisher_;


    rclcpp::Service<
        std_srvs::srv::Trigger>::SharedPtr
        status_service_;


    rclcpp::TimerBase::SharedPtr
        timer_;

};


}


int main(
    int argc,
    char** argv
)
{
    rclcpp::init(
        argc,
        argv);


    auto node =
        std::make_shared<
            booster_t2_ros_bridge::
                BoosterT2BridgeNode>();


    rclcpp::spin(
        node);


    rclcpp::shutdown();


    return 0;
}
