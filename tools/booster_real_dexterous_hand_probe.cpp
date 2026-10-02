#include <iostream>
#include <string>
#include <vector>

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
            << "Status only:\n"
            << "  "
            << argv[0]
            << " eth0 0\n"
            << "\n"
            << "Physical official Inspire grasp test:\n"
            << "  "
            << argv[0]
            << " eth0 0 "
            << "--execute "
            << "--compatible-inspire-confirmed "
            << "--side right\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    bool execute = false;
    bool compatible_inspire_confirmed = false;

    std::string side = "right";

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
            "--compatible-inspire-confirmed")
        {
            compatible_inspire_confirmed = true;
        }
        else if (
            arg == "--side" &&
            i + 1 < argc)
        {
            side = argv[++i];
        }
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL DEXTEROUS-HAND PROBE\n"
        << " ControlDexterousHand RPC ONLY\n"
        << "============================================================\n"
        << "interface=" << interface << "\n"
        << "domain_id=" << domain_id << "\n"
        << "execute=" << (execute ? "true" : "false") << "\n"
        << "side=" << side << "\n"
        << "hand_type=INSPIRE\n"
        << "axis_count=6\n"
        << "profile=OFFICIAL_GRASP_350_400_800\n"
        << "low_cmd_used=false\n"
        << "joint_ctrl_used=false\n"
        << "arm_controller_used=false\n"
        << "upper_body_custom_control=false\n"
        << "direct_finger_motor_command=false\n"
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
            << "[BLOCKED] GetHands failed"
            << std::endl;

        return 3;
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
            << "[BLOCKED] GetMode failed"
            << std::endl;

        return 4;
    }

    if (!execute)
    {
        std::cout
            << "[PASS] status-only probe"
            << std::endl;

        std::cout
            << "[PASS] ControlDexterousHand not sent"
            << std::endl;

        return 0;
    }

    if (!compatible_inspire_confirmed)
    {
        std::cout
            << "[BLOCKED] Physical execution requires "
            << "--compatible-inspire-confirmed"
            << std::endl;

        return 5;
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
        std::cout
            << "[BLOCKED] side must be left or right"
            << std::endl;

        return 6;
    }

    std::vector<
        booster::robot::b1::DexterousFingerParameter>
        axes;

    for (int32_t seq = 0; seq < 6; ++seq)
    {
        booster::robot::b1::
            DexterousFingerParameter axis;

        axis.seq_ = seq;

        /*
         * Exact values from the official
         * Booster HandGrasp() example.
         */
        axis.angle_ = 350;
        axis.force_ = 400;
        axis.speed_ = 800;

        axes.push_back(axis);
    }

    const int32_t rc =
        client.ControlDexterousHand(
            axes,
            hand_index,
            booster::robot::b1::
                BoosterHandType::kInspireHand);

    std::cout
        << "ControlDexterousHand rc="
        << rc
        << std::endl;

    if (rc != 0)
    {
        std::cout
            << "[REAL ACTION NOT ACCEPTED]"
            << std::endl;

        return 7;
    }

    std::cout
        << "[PASS] ControlDexterousHand accepted"
        << std::endl;

    return 0;
}
