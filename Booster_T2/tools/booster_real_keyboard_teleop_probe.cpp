#include <iostream>
#include <string>

#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/rpc/error.hpp>

int main(
    int argc,
    char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage: "
            << argv[0]
            << " <network_interface> [domain_id]"
            << std::endl;

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 SECTION 28 REAL KEYBOARD PROBE\n"
        << " STATUS ONLY — KEYBOARD MOTION DISABLED\n"
        << "============================================================\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "keyboard_motion_enabled=false\n"
        << "Move_called=false\n"
        << "MoveCommand_called=false\n"
        << "ChangeMode_called=false\n"
        << "motion_commands_sent=0\n"
        << "low_level_publishers=0\n"
        << "joint_ctrl_used=false\n"
        << "custom_gait=false\n"
        << "============================================================"
        << std::endl;

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        interface);

    booster::robot::b1::B1LocoClient client;

    client.Init();

    if (!client.WaitForService(3000))
    {
        std::cout
            << "[REAL TEST NOT READY] "
            << "B1LocoClient service unavailable"
            << std::endl;

        return 2;
    }

    std::cout
        << "[PASS] B1LocoClient service available"
        << std::endl;

    booster::robot::b1::GetModeResponse mode;

    const int32_t rc =
        client.GetMode(mode);

    std::cout
        << "GetMode rc="
        << rc
        << std::endl;

    if (
        rc !=
        booster::robot::
            kRpcStatusCodeSuccess)
    {
        std::cout
            << "[REVIEW] GetMode failed"
            << std::endl;

        return 3;
    }

    std::cout
        << "current_mode="
        << static_cast<int>(
               mode.mode_)
        << std::endl;

    std::cout
        << "motion_commands_sent=0"
        << std::endl;

    std::cout
        << "[PASS] keyboard teleop readiness status"
        << std::endl;

    return 0;
}
