#include <iostream>
#include <string>

#include <booster/robot/b1/b1_api_const.hpp>
#include <booster/robot/b1/b1_loco_api.hpp>
#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage:\n"
            << "  "
            << argv[0]
            << " <iface> [domain_id]\n"
            << "\n"
            << "Status-only:\n"
            << "  "
            << argv[0]
            << " eth0 0\n"
            << "\n"
            << "Physical execution:\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute "
            << "--compatible-gripper-confirmed "
            << "--side right "
            << "--position 500 "
            << "--force 200 "
            << "--speed 200\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    bool execute = false;
    bool compatible_confirmed = false;

    std::string side = "right";

    int position = 500;
    int force = 200;
    int speed = 200;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--execute")
        {
            execute = true;
        }
        else if (
            arg ==
            "--compatible-gripper-confirmed")
        {
            compatible_confirmed = true;
        }
        else if (
            arg == "--side" &&
            i + 1 < argc)
        {
            side = argv[++i];
        }
        else if (
            arg == "--position" &&
            i + 1 < argc)
        {
            position =
                std::stoi(argv[++i]);
        }
        else if (
            arg == "--force" &&
            i + 1 < argc)
        {
            force =
                std::stoi(argv[++i]);
        }
        else if (
            arg == "--speed" &&
            i + 1 < argc)
        {
            speed =
                std::stoi(argv[++i]);
        }
    }

    if (
        position < 0 ||
        position > 1000 ||
        force < 50 ||
        force > 1000 ||
        speed < 1 ||
        speed > 1000)
    {
        std::cerr
            << "[BLOCKED] Invalid gripper "
            << "scaled parameters"
            << std::endl;

        return 3;
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL GRIPPER PROBE\n"
        << " OFFICIAL ControlGripper RPC ONLY\n"
        << "============================================================\n"
        << "interface=" << interface << "\n"
        << "domain_id=" << domain_id << "\n"
        << "execute=" << (execute ? "true" : "false") << "\n"
        << "side=" << side << "\n"
        << "position=" << position << "\n"
        << "force=" << force << "\n"
        << "speed=" << speed << "\n"
        << "low_cmd_used=false\n"
        << "joint_ctrl_used=false\n"
        << "arm_controller_used=false\n"
        << "direct_motor_command=false\n"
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

    booster::robot::b1::DeviceInfo hands_info;

    const int32_t hands_rc =
        client.GetHands(hands_info);

    std::cout
        << "GetHands rc="
        << hands_rc
        << std::endl;

    if (hands_rc != 0)
    {
        std::cout
            << "[BLOCKED] Unable to obtain "
            << "installed hand catalog"
            << std::endl;

        return 4;
    }

    booster::robot::b1::GetModeResponse mode;

    const int32_t mode_rc =
        client.GetMode(mode);

    std::cout
        << "GetMode rc="
        << mode_rc
        << std::endl;

    if (mode_rc != 0)
    {
        std::cout
            << "[BLOCKED] Robot mode query failed"
            << std::endl;

        return 5;
    }

    if (!execute)
    {
        std::cout
            << "[PASS] status-only probe"
            << std::endl;

        std::cout
            << "[PASS] ControlGripper not sent"
            << std::endl;

        return 0;
    }

    if (!compatible_confirmed)
    {
        std::cout
            << "[BLOCKED] Physical execution requires "
            << "--compatible-gripper-confirmed"
            << std::endl;

        return 6;
    }

    booster::robot::b1::HandIndex hand_index;

    if (side == "left")
    {
        hand_index =
            booster::robot::b1::kLeftHand;
    }
    else if (side == "right")
    {
        hand_index =
            booster::robot::b1::kRightHand;
    }
    else
    {
        std::cerr
            << "[BLOCKED] side must be left or right"
            << std::endl;

        return 7;
    }

    booster::robot::b1::GripperMotionParameter motion(
        position,
        force,
        speed);

    const int32_t rc =
        client.ControlGripper(
            motion,
            booster::robot::b1::
                GripperControlMode::kPosition,
            hand_index);

    std::cout
        << "ControlGripper rc="
        << rc
        << std::endl;

    if (rc != 0)
    {
        std::cout
            << "[REAL ACTION NOT ACCEPTED]"
            << std::endl;

        return 8;
    }

    std::cout
        << "[PASS] ControlGripper request accepted"
        << std::endl;

    return 0;
}
