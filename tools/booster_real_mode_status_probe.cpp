#include <cstdlib>
#include <iostream>
#include <string>

#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/b1/b1_loco_client.hpp>

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cerr
            << "Usage: "
            << argv[0]
            << " <network_interface> [domain_id] [robot_name]"
            << std::endl;

        return 1;
    }

    const std::string network_interface =
        argv[1];

    int domain_id = 0;

    if (argc >= 3)
    {
        domain_id =
            std::atoi(argv[2]);
    }

    std::string robot_name;

    if (argc >= 4)
    {
        robot_name =
            argv[3];
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL MODE / STATUS PROBE\n"
        << " READ ONLY\n"
        << "============================================================\n"
        << "network_interface="
        << network_interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "commands_sent=0\n"
        << "ChangeMode_called=false\n"
        << "============================================================"
        << std::endl;

    /*
     * Transport must be initialized before B1LocoClient::Init().
     */

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

    booster::robot::b1::B1LocoClient client;

    if (robot_name.empty())
    {
        client.Init();
    }
    else
    {
        client.Init(robot_name);
    }

    /*
     * Wait for the RPC service.
     *
     * This is still read-only.
     */

    const bool service_ready =
        client.WaitForService(
            5000,
            true);

    std::cout
        << "service_ready="
        << service_ready
        << std::endl;

    if (!service_ready)
    {
        std::cerr
            << "[FAIL] locomotion service unavailable"
            << std::endl;

        return 2;
    }

    /*
     * --------------------------------------------------------
     * GET MODE
     * --------------------------------------------------------
     */

    booster::robot::b1::GetModeResponse mode_response;

    const int32_t mode_ret =
        client.GetMode(
            mode_response);

    std::cout
        << "get_mode.ret="
        << mode_ret
        << std::endl;

    if (mode_ret == 0)
    {
        std::cout
            << "current_mode="
            << static_cast<int>(
                mode_response.mode_)
            << std::endl;
    }

    /*
     * --------------------------------------------------------
     * GET STATUS
     * --------------------------------------------------------
     */

    booster::robot::b1::GetStatusResponse status_response;

    const int32_t status_ret =
        client.GetStatus(
            status_response);

    std::cout
        << "get_status.ret="
        << status_ret
        << std::endl;

    if (status_ret == 0)
    {
        std::cout
            << "status.current_mode="
            << static_cast<int>(
                status_response.current_mode_)
            << std::endl;

        std::cout
            << "status.current_body_control="
            << static_cast<int>(
                status_response.current_body_control_)
            << std::endl;

        std::cout
            << "status.action_count="
            << status_response.current_actions_.size()
            << std::endl;

        for (
            std::size_t i = 0;
            i <
            status_response.current_actions_.size();
            ++i)
        {
            std::cout
                << "status.action["
                << i
                << "]="
                << static_cast<int>(
                    status_response.current_actions_[i])
                << std::endl;
        }
    }

    /*
     * Strong consistency check:
     *
     * GetMode() and GetStatus().current_mode should agree
     * when both RPC calls succeed close together.
     */

    if (
        mode_ret == 0 &&
        status_ret == 0)
    {
        const int mode_a =
            static_cast<int>(
                mode_response.mode_);

        const int mode_b =
            static_cast<int>(
                status_response.current_mode_);

        std::cout
            << "mode_consistent="
            << (mode_a == mode_b)
            << std::endl;

        if (mode_a != mode_b)
        {
            std::cerr
                << "[WARN] GetMode and GetStatus returned different modes"
                << std::endl;
        }
    }

    std::cout
        << "commands_sent=0"
        << std::endl;

    std::cout
        << "ChangeMode_called=false"
        << std::endl;

    if (
        mode_ret != 0 ||
        status_ret != 0)
    {
        std::cerr
            << "[FAIL] mode/status RPC query"
            << std::endl;

        return 3;
    }

    std::cout
        << "[PASS] GetMode"
        << std::endl;

    std::cout
        << "[PASS] GetStatus"
        << std::endl;

    std::cout
        << "[PASS] Section 07 real mode/status probe"
        << std::endl;

    return 0;
}
