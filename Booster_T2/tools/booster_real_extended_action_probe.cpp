#include <iostream>
#include <string>

#include <booster/robot/b1/b1_loco_api.hpp>
#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage: "
            << argv[0]
            << " <iface> [domain_id]"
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
        << " BOOSTER T2 SECTION 24 REAL PROBE\n"
        << " READ-ONLY CAPABILITY VALIDATION\n"
        << "============================================================\n"
        << "interface=" << interface << "\n"
        << "domain_id=" << domain_id << "\n"
        << "commands_sent=0\n"
        << "load_custom_traj_called=false\n"
        << "activate_custom_traj_called=false\n"
        << "unload_custom_traj_called=false\n"
        << "record_trajectory_called=false\n"
        << "replay_trajectory_called=false\n"
        << "upper_body_custom_control_called=false\n"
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

    booster::robot::b1::
        GetTrainedTrajStatusResponse response;

    const int32_t rc =
        client.GetTrainedTrajStatus(response);

    std::cout
        << "GetTrainedTrajStatus rc="
        << rc
        << std::endl;

    if (rc != 0)
    {
        std::cout
            << "[REVIEW] trained trajectory status "
            << "query not accepted"
            << std::endl;

        return 3;
    }

    std::cout
        << "[PASS] GetTrainedTrajStatus read-only query"
        << std::endl;

    std::cout
        << "commands_sent=0"
        << std::endl;

    return 0;
}
