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
            << " <network_interface> [domain_id]\n"
            << "\n"
            << "Status-only default:\n"
            << "  "
            << argv[0]
            << " eth0 0\n"
            << "\n"
            << "Explicit execution:\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute --action wave\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute --action handshake\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute --action chest-up\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute --action chest-down\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute --action bow-and-arrow\n"
            << "  "
            << argv[0]
            << " eth0 0 --execute --action charleston\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    bool execute = false;

    std::string action;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--execute")
        {
            execute = true;
        }

        if (
            arg == "--action" &&
            i + 1 < argc)
        {
            action =
                argv[i + 1];

            ++i;
        }
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 BUILT-IN ACTION PROBE\n"
        << " OFFICIAL B1LocoClient RPC ONLY\n"
        << "============================================================\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "execute="
        << (execute ? "true" : "false")
        << "\n"
        << "action="
        << (action.empty() ? "NONE" : action)
        << "\n"
        << "low_cmd_used=false\n"
        << "joint_ctrl_used=false\n"
        << "arm_controller_used=false\n"
        << "custom_arm_controller=false\n"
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

    booster::robot::b1::GetModeResponse mode_response;

    const int32_t mode_rc =
        client.GetMode(mode_response);

    std::cout
        << "GetMode rc="
        << mode_rc
        << std::endl;

    if (!execute)
    {
        std::cout
            << "[PASS] status-only probe"
            << std::endl;

        std::cout
            << "[PASS] no built-in action command sent"
            << std::endl;

        return 0;
    }

    if (action.empty())
    {
        std::cerr
            << "[BLOCKED] --execute requires --action"
            << std::endl;

        return 3;
    }

    int32_t rc = -1;

    if (action == "wave")
    {
        /*
         * T2 supports START only.
         * Do NOT send kHandClose as a manual stop.
         */
        std::cout
            << "Executing WaveHand(kHandOpen)"
            << std::endl;

        rc =
            client.WaveHand(
                booster::robot::b1::kHandOpen);
    }
    else if (action == "handshake")
    {
        /*
         * Factory-action capability dependent.
         */
        std::cout
            << "Executing Handshake(kHandOpen)"
            << std::endl;

        rc =
            client.Handshake(
                booster::robot::b1::kHandOpen);
    }
    else if (action == "chest-up")
    {
        std::cout
            << "Executing HandOnChestGreeting(true)"
            << std::endl;

        rc =
            client.HandOnChestGreeting(true);
    }
    else if (action == "chest-down")
    {
        /*
         * SDK note:
         * lower request is valid only while
         * the raised greeting trajectory is active.
         */
        std::cout
            << "Executing HandOnChestGreeting(false)"
            << std::endl;

        rc =
            client.HandOnChestGreeting(false);
    }
    else if (action == "bow-and-arrow")
    {
        std::cout
            << "Executing WholeBodyDance(kBowAndArrow)"
            << std::endl;

        rc =
            client.WholeBodyDance(
                booster::robot::b1::WholeBodyDanceId::
                    kBowAndArrow);
    }
    else if (action == "charleston")
    {
        std::cout
            << "Executing WholeBodyDance(kCharlestonDance)"
            << std::endl;

        rc =
            client.WholeBodyDance(
                booster::robot::b1::WholeBodyDanceId::
                    kCharlestonDance);
    }
    else
    {
        std::cerr
            << "[BLOCKED] Unknown action: "
            << action
            << std::endl;

        return 4;
    }

    std::cout
        << "RPC return code="
        << rc
        << std::endl;

    if (rc != 0)
    {
        std::cout
            << "[REAL ACTION NOT ACCEPTED] "
            << action
            << std::endl;

        return 5;
    }

    std::cout
        << "[PASS] Official built-in RPC accepted: "
        << action
        << std::endl;

    return 0;
}
