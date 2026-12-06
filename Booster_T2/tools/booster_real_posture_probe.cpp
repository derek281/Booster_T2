#include <chrono>
#include <cstdlib>
#include <iostream>
#include <string>
#include <thread>

#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/rpc/error.hpp>

namespace {

void PrintStatus(
    booster::robot::b1::B1LocoClient& client,
    const std::string& prefix)
{
    booster::robot::b1::GetModeResponse mode;
    booster::robot::b1::GetStatusResponse status;

    const int32_t mode_rc =
        client.GetMode(mode);

    const int32_t status_rc =
        client.GetStatus(status);

    std::cout
        << prefix
        << ".get_mode_rc="
        << mode_rc
        << std::endl;

    if (
        mode_rc ==
        booster::robot::kRpcStatusCodeSuccess)
    {
        std::cout
            << prefix
            << ".mode="
            << static_cast<int>(mode.mode_)
            << std::endl;
    }

    std::cout
        << prefix
        << ".get_status_rc="
        << status_rc
        << std::endl;

    if (
        status_rc ==
        booster::robot::kRpcStatusCodeSuccess)
    {
        std::cout
            << prefix
            << ".current_mode="
            << static_cast<int>(
                   status.current_mode_)
            << std::endl;

        std::cout
            << prefix
            << ".body_control="
            << static_cast<int>(
                   status.current_body_control_)
            << std::endl;

        std::cout
            << prefix
            << ".action_count="
            << status.current_actions_.size()
            << std::endl;
    }
}

}  // namespace

int main(
    int argc,
    char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage:\n"
            << "  "
            << argv[0]
            << " <network_interface> [domain_id] [robot_name] [--execute]\n\n"

            << "Default mode:\n"
            << "  READ-ONLY service/status verification\n\n"

            << "Physical command mode:\n"
            << "  add --execute\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    int domain_id = 0;

    if (argc >= 3)
    {
        domain_id =
            std::atoi(argv[2]);
    }

    std::string robot_name;

    bool execute = false;

    for (int i = 3; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--execute")
        {
            execute = true;
        }
        else
        {
            robot_name = arg;
        }
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL POSTURE PROBE\n"
        << "============================================================\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "robot_name="
        << (
            robot_name.empty()
                ? "<default>"
                : robot_name)
        << "\n"
        << "execute="
        << execute
        << "\n"
        << "low_level_publishers=0\n"
        << "joint_ctrl_used=false\n"
        << "custom_controller=false\n"
        << "============================================================"
        << std::endl;

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        interface);

    booster::robot::b1::B1LocoClient client;

    if (robot_name.empty())
    {
        client.Init();
    }
    else
    {
        client.Init(robot_name);
    }

    std::cout
        << "Waiting for Loco service..."
        << std::endl;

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

    PrintStatus(
        client,
        "before");

    if (!execute)
    {
        std::cout
            << "============================================================"
            << std::endl;

        std::cout
            << "[PASS] REAL DRY-RUN"
            << std::endl;

        std::cout
            << "Commands sent=0"
            << std::endl;

        std::cout
            << "To physically test standing:"
            << std::endl;

        std::cout
            << "rerun with --execute"
            << std::endl;

        return 0;
    }

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " EXECUTING PHYSICAL POSTURE COMMANDS"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "Step 1: ChangeMode(kPrepare)"
        << std::endl;

    const int32_t prepare_rc =
        client.ChangeMode(
            booster::robot::RobotMode::kPrepare);

    std::cout
        << "prepare_rpc_code="
        << prepare_rc
        << std::endl;

    if (
        prepare_rc !=
        booster::robot::kRpcStatusCodeSuccess)
    {
        std::cerr
            << "[FAIL] ChangeMode(kPrepare)"
            << std::endl;

        return 3;
    }

    std::this_thread::sleep_for(
        std::chrono::seconds(2));

    PrintStatus(
        client,
        "after_prepare");

    std::cout
        << "Step 2: GetUp()"
        << std::endl;

    const int32_t get_up_rc =
        client.GetUp();

    std::cout
        << "get_up_rpc_code="
        << get_up_rc
        << std::endl;

    if (
        get_up_rc !=
        booster::robot::kRpcStatusCodeSuccess)
    {
        std::cerr
            << "[FAIL] GetUp()"
            << std::endl;

        return 4;
    }

    std::this_thread::sleep_for(
        std::chrono::seconds(6));

    PrintStatus(
        client,
        "after_get_up");

    std::cout
        << "low_level_publishers=0"
        << std::endl;

    std::cout
        << "joint_ctrl_used=false"
        << std::endl;

    std::cout
        << "[PASS] Prepare command accepted"
        << std::endl;

    std::cout
        << "[PASS] GetUp command accepted"
        << std::endl;

    std::cout
        << "[PASS] Section 12 real posture command path"
        << std::endl;

    return 0;
}
