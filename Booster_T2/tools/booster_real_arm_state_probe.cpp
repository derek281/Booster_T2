#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <memory>
#include <string>
#include <thread>


#include <booster/robot/b1/b1_api_const.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/channel/channel_subscriber.hpp>
#include <booster/idl/b1/LowState.h>

namespace {

std::atomic<uint64_t> g_message_count{0};

constexpr std::array<
    booster::robot::b1::JointIndexWith7DofArm,
    14>
kArmJoints{{
    booster::robot::b1::JointIndexWith7DofArm::
        kLeftShoulderPitch,

    booster::robot::b1::JointIndexWith7DofArm::
        kLeftShoulderRoll,

    booster::robot::b1::JointIndexWith7DofArm::
        kLeftElbowPitch,

    booster::robot::b1::JointIndexWith7DofArm::
        kLeftElbowYaw,

    booster::robot::b1::JointIndexWith7DofArm::
        kLeftWristPitch,

    booster::robot::b1::JointIndexWith7DofArm::
        kLeftWristYaw,

    booster::robot::b1::JointIndexWith7DofArm::
        kLeftHandRoll,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightShoulderPitch,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightShoulderRoll,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightElbowPitch,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightElbowYaw,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightWristPitch,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightWristYaw,

    booster::robot::b1::JointIndexWith7DofArm::
        kRightHandRoll
}};

constexpr std::array<const char*, 14>
kArmNames{{
    "LeftShoulderPitch",
    "LeftShoulderRoll",
    "LeftElbowPitch",
    "LeftElbowYaw",
    "LeftWristPitch",
    "LeftWristYaw",
    "LeftHandRoll",

    "RightShoulderPitch",
    "RightShoulderRoll",
    "RightElbowPitch",
    "RightElbowYaw",
    "RightWristPitch",
    "RightWristYaw",
    "RightHandRoll"
}};

void HandleLowState(
    const void* raw)
{
    if (!raw)
    {
        return;
    }

    const auto* state =
        static_cast<
            const booster_interface::msg::LowState*>(
                raw);

    const auto& motors =
        state->motor_state_serial();

    const auto count =
        motors.size();

    const auto sequence =
        ++g_message_count;

    std::cout
        << "============================================================\n"
        << "LowState message="
        << sequence
        << "\n"
        << "serial_motor_count="
        << count
        << "\n";

    if (
        count <
        booster::robot::b1::kJointCnt7DofArm)
    {
        std::cout
            << "[INVALID] expected at least "
            << booster::robot::b1::kJointCnt7DofArm
            << " serial motor states for T2 layout\n";

        return;
    }

    for (std::size_t i = 0;
         i < kArmJoints.size();
         ++i)
    {
        const auto joint_index =
            static_cast<std::size_t>(
                kArmJoints[i]);

        const auto& motor =
            motors[joint_index];

        std::cout
            << "arm["
            << i
            << "]"
            << " joint_index="
            << joint_index
            << " name="
            << kArmNames[i]
            << " dq="
            << motor.dq()
            << " ddq="
            << motor.ddq()
            << " tau_est="
            << motor.tau_est()
            << "\n";
    }

    std::cout
        << "[PASS] extracted 14 T2 arm joints"
        << std::endl;
}

}  // namespace

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage:\n"
            << "  "
            << argv[0]
            << " <network_interface> [domain_id] [seconds]\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    const int seconds =
        argc >= 4
            ? std::stoi(argv[3])
            : 5;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL ARM STATE PROBE\n"
        << " READ ONLY\n"
        << "============================================================\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "duration_seconds="
        << seconds
        << "\n"
        << "topic=rt/low_state\n"
        << "expected_t2_joint_count=29\n"
        << "arm_joint_count=14\n"
        << "left_arm_joint_count=7\n"
        << "right_arm_joint_count=7\n"
        << "command_publishers=0\n"
        << "joint_ctrl_used=false\n"
        << "arm_controller_used=false\n"
        << "read_only=true\n"
        << "============================================================"
        << std::endl;

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        interface);

    booster::robot::ChannelSubscriber<
        booster_interface::msg::LowState>
        subscriber(
            "rt/low_state",
            HandleLowState);

    subscriber.InitChannel();

    std::cout
        << "subscriber_topic="
        << subscriber.GetChannelName()
        << std::endl;

    std::cout
        << "matched_publications="
        << subscriber.GetMatchedPublicationsCount()
        << std::endl;

    std::this_thread::sleep_for(
        std::chrono::seconds(seconds));

    const auto received =
        g_message_count.load();

    std::cout
        << "messages_received="
        << received
        << std::endl;

    subscriber.CloseChannel();

    if (received == 0)
    {
        std::cout
            << "[REAL TEST NOT READY] No LowState messages received"
            << std::endl;

        return 4;
    }

    std::cout
        << "[PASS] T2 arm state received"
        << std::endl;

    std::cout
        << "[PASS] no arm commands sent"
        << std::endl;

    return 0;
}
