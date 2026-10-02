#include <iostream>
#include <string>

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
        << " BOOSTER T2 SECTION 26 REAL PROBE\n"
        << " STATUS ONLY — NO SEQUENCE EXECUTION\n"
        << "============================================================\n"
        << "interface=" << interface << "\n"
        << "domain_id=" << domain_id << "\n"
        << "commands_sent=0\n"
        << "WaveHand_called=false\n"
        << "Handshake_called=false\n"
        << "HandOnChestGreeting_called=false\n"
        << "WholeBodyDance_called=false\n"
        << "LieDown_called=false\n"
        << "GetUp_called=false\n"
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
        GetModeResponse mode_response;

    const int32_t mode_rc =
        client.GetMode(
            mode_response);

    std::cout
        << "GetMode rc="
        << mode_rc
        << std::endl;

    std::cout
        << "commands_sent=0"
        << std::endl;

    if (mode_rc != 0)
    {
        std::cout
            << "[REVIEW] GetMode failed"
            << std::endl;

        return 3;
    }

    std::cout
        << "[PASS] status-only sequence readiness probe"
        << std::endl;

    return 0;
}
