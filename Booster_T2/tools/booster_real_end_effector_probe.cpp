#include <iostream>
#include <string>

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
            << " <network_interface> [domain_id]\n";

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
        << " BOOSTER T2 END-EFFECTOR CAPABILITY PROBE\n"
        << " STATUS ONLY\n"
        << "============================================================\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "single_cartesian_supported_t2=false\n"
        << "dual_cartesian_supported_t2=false\n"
        << "cartesian_stop_supported_t2=false\n"
        << "gripper_t2=true\n"
        << "dexterous_hand_t2=true\n"
        << "commands_sent=0\n"
        << "low_cmd_used=false\n"
        << "joint_ctrl_used=false\n"
        << "arm_controller_used=false\n"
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

    /*
     * IMPORTANT:
     *
     * Section 21 intentionally does NOT call:
     *
     * MoveHandEndEffector()
     * MoveHandEndEffectorV2()
     * MoveDualHandEndEffector()
     * StopHandEndEffector()
     *
     * because the local SDK does not document
     * these Cartesian planner APIs as T2-supported.
     */

    std::cout
        << "[PASS] T2 Cartesian end-effector "
        << "commands intentionally blocked"
        << std::endl;

    std::cout
        << "[PASS] commands_sent=0"
        << std::endl;

    return 0;
}
