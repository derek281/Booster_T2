#include <chrono>
#include <cstdint>
#include <functional>
#include <memory>
#include <string>

#include "geometry_msgs/msg/twist.hpp"
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/bool.hpp"
#include "std_msgs/msg/string.hpp"

#include "booster_t2/booster_t2_wrapper.hpp"
#include "booster_t2/booster_t2_wrapper_formatter.hpp"

#include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp"
#include "booster_t2_ros_bridge/ros_teleop_core.hpp"
#include "booster_t2_ros_bridge/ros_teleop_formatter.hpp"


using namespace std::chrono_literals;


namespace booster_t2_ros_bridge
{


class BoosterT2TeleopNode final
    : public rclcpp::Node
{

public:

    BoosterT2TeleopNode()
        : Node(
              "booster_t2_teleop"),
          teleop_core_(
              static_cast<std::uint32_t>(
                  declare_parameter<int>(
                      "watchdog_ms",
                      500)))
    {
        const bool sdk_backend_enabled =
            declare_parameter<bool>(
                "sdk_backend_enabled",
                false
            );

        const int sdk_domain_id =
            declare_parameter<int>(
                "sdk_domain_id",
                0
            );

        const std::string sdk_network_interface =
            declare_parameter<std::string>(
                "sdk_network_interface",
                ""
            );

        wrapper_.Initialize(
            "ros2-teleop-dry-run");


        booster_t2::WrapperCapabilities
            capabilities;


        capabilities.read_only_state =
            true;

        capabilities.locomotion =
            true;


        wrapper_.SetCapabilities(
            capabilities);

        /*
         * SDK_LOCOMOTION_BACKEND_BOUND
         *
         * The real official SDK backend is now structurally connected.
         *
         * Physical execution remains impossible in this stage because
         * wrapper execution stays disabled and every teleop request
         * continues to use request.execute = false.
         */
        wrapper_.SetBackend(
            booster_t2::WrapperOperation::LOCOMOTION,
            [this](
                const booster_t2::WrapperOperationRequest& request,
                std::string& reason
            )
            {
                return
                    sdk_locomotion_backend_.MoveCommand(
                        request.value_a,
                        request.value_b,
                        request.value_c,
                        reason
                    );
            }
        );

        /*
         * SDK_STOP_BACKEND_BOUND
         *
         * Register the official high-level zero-velocity STOP path.
         *
         * Registration alone does not permit physical execution.
         */
        wrapper_.SetBackend(
            booster_t2::WrapperOperation::STOP,
            [this](
                const booster_t2::WrapperOperationRequest&,
                std::string& reason
            )
            {
                return
                    sdk_locomotion_backend_.StopCommand(
                        reason
                    );
            }
        );


        /*
         * SDK_BACKEND_OPTIONAL_INITIALIZATION
         *
         * This only initializes the official Booster SDK transport.
         * It does NOT grant physical execution authority.
         *
         * Default:
         *   sdk_backend_enabled = false
         */
        if(sdk_backend_enabled)
        {
            std::string sdk_reason;

            const bool sdk_ready =
                sdk_locomotion_backend_.Initialize(
                    sdk_domain_id,
                    sdk_network_interface,
                    sdk_reason
                );

            if(sdk_ready)
            {
                RCLCPP_INFO(
                    get_logger(),
                    "Booster SDK locomotion backend ready: %s",
                    sdk_reason.c_str()
                );
            }
            else
            {
                RCLCPP_ERROR(
                    get_logger(),
                    "Booster SDK locomotion backend unavailable: %s",
                    sdk_reason.c_str()
                );
            }
        }
        else
        {
            RCLCPP_INFO(
                get_logger(),
                "Booster SDK locomotion backend initialization: disabled"
            );
        }




        /*
         * Important:
         *
         * Section 35 software acceptance does NOT enable
         * physical execution.
         */
        wrapper_.SetExecutionEnabled(
            false);


        wrapper_.SetApplicationState(
            booster_t2::ApplicationState::READY,
            "ROS 2 teleop ready");


        wrapper_.SetApplicationState(
            booster_t2::ApplicationState::ACTIVE,
            "ROS 2 teleop active");


        cmd_vel_subscriber_ =
            create_subscription<
                geometry_msgs::msg::Twist>(
                    "/booster_t2/teleop/cmd_vel",
                    10,
                    std::bind(
                        &BoosterT2TeleopNode::
                            HandleCmdVel,
                        this,
                        std::placeholders::_1));


        deadman_subscriber_ =
            create_subscription<
                std_msgs::msg::Bool>(
                    "/booster_t2/teleop/deadman",
                    10,
                    std::bind(
                        &BoosterT2TeleopNode::
                            HandleDeadman,
                        this,
                        std::placeholders::_1));


        execute_subscriber_ =
            create_subscription<
                std_msgs::msg::Bool>(
                    "/booster_t2/teleop/execute_enable",
                    10,
                    std::bind(
                        &BoosterT2TeleopNode::
                            HandleExecuteRequest,
                        this,
                        std::placeholders::_1));


        status_publisher_ =
            create_publisher<
                std_msgs::msg::String>(
                    "/booster_t2/teleop/status",
                    10);


        watchdog_timer_ =
            create_wall_timer(
                100ms,
                std::bind(
                    &BoosterT2TeleopNode::
                        HandleWatchdog,
                    this));


        PublishDecision(
            teleop_core_.CurrentDecision());


        RCLCPP_INFO(
            get_logger(),
            "Booster T2 ROS 2 teleop started");


        RCLCPP_INFO(
            get_logger(),
            "physical SDK execution: disabled");


        RCLCPP_INFO(
            get_logger(),
            "vx limit: %.2f m/s",
            RosTeleopCore::kMaxVx);


        RCLCPP_INFO(
            get_logger(),
            "vy limit: %.2f m/s",
            RosTeleopCore::kMaxVy);


        RCLCPP_INFO(
            get_logger(),
            "vyaw limit: %.2f rad/s",
            RosTeleopCore::kMaxVyaw);
    }


private:

    void HandleCmdVel(
        const geometry_msgs::msg::Twist::SharedPtr
            message
    )
    {
        RosTeleopCommand command;


        command.vx =
            message->linear.x;


        command.vy =
            message->linear.y;


        command.vyaw =
            message->angular.z;


        auto decision =
            teleop_core_.AcceptCommand(
                command);


        if(
            decision.valid &&
            !decision.stop_required)
        {
            booster_t2::WrapperOperationRequest
                request;


            request.operation =
                booster_t2::WrapperOperation::
                    LOCOMOTION;


            request.value_a =
                decision.command.vx;


            request.value_b =
                decision.command.vy;


            request.value_c =
                decision.command.vyaw;


            request.duration_ms =
                1000;


            /*
             * Section 35 remains dry-run.
             *
             * execute_enable is recorded in status but does
             * not become physical execution authority here.
             */
            request.execute =
                false;


            const auto wrapper_result =
                wrapper_.Request(
                    request);


            if(!wrapper_result.accepted)
            {
                decision.valid =
                    false;


                decision.stop_required =
                    true;


                decision.command =
                    RosTeleopCommand{};


                decision.reason =
                    std::string(
                        "WRAPPER_REJECTED:") +
                    wrapper_result.reason;
            }
        }


        PublishDecision(
            decision);
    }


    void HandleDeadman(
        const std_msgs::msg::Bool::SharedPtr
            message
    )
    {
        teleop_core_.SetDeadman(
            message->data);


        PublishDecision(
            teleop_core_.CurrentDecision());
    }


    void HandleExecuteRequest(
        const std_msgs::msg::Bool::SharedPtr
            message
    )
    {
        teleop_core_.SetExecuteRequested(
            message->data);


        PublishDecision(
            teleop_core_.CurrentDecision());
    }


    void HandleWatchdog()
    {
        /*
         * Evaluate the stale-command watchdog and always publish
         * the current decision.
         *
         * Continuous status publication is intentional:
         *
         * - late ROS subscribers immediately receive current state
         * - the dashboard can attach at any time
         * - status does not depend on subscribing before an event
         */
        const auto current =
            teleop_core_.EvaluateWatchdog();


        PublishDecision(
            current);
    }


    void PublishDecision(
        const RosTeleopDecision& decision
    )
    {
        std_msgs::msg::String message;


        message.data =
            RosTeleopFormatter::
                FormatDecision(
                    decision);


        status_publisher_->publish(
            message);
    }


    BoosterSdkLocomotionBackend
        sdk_locomotion_backend_;


    booster_t2::BoosterT2Wrapper
        wrapper_;


    RosTeleopCore
        teleop_core_;


    rclcpp::Subscription<
        geometry_msgs::msg::Twist>::SharedPtr
        cmd_vel_subscriber_;


    rclcpp::Subscription<
        std_msgs::msg::Bool>::SharedPtr
        deadman_subscriber_;


    rclcpp::Subscription<
        std_msgs::msg::Bool>::SharedPtr
        execute_subscriber_;


    rclcpp::Publisher<
        std_msgs::msg::String>::SharedPtr
        status_publisher_;


    rclcpp::TimerBase::SharedPtr
        watchdog_timer_;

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
                BoosterT2TeleopNode>();


    rclcpp::spin(
        node);


    rclcpp::shutdown();


    return 0;
}
