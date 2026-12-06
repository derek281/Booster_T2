#include <chrono>
#include <cstdlib>
#include <iostream>
#include <string>
#include <thread>

#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/rpc/error.hpp>

#include "booster_t2/locomotion_supervisor.hpp"
#include "booster_t2/locomotion_supervisor_formatter.hpp"

namespace {

bool RpcOk(int32_t code)
{
    return
        code ==
        booster::robot::kRpcStatusCodeSuccess;
}

int Stop(
    booster::robot::b1::B1LocoClient& client)
{
    return
        client.Move(
            0.0F,
            0.0F,
            0.0F);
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
            << " <network_interface> [domain_id] [--execute] [--deadman]\n\n"
            << "Physical motion requires BOTH:\n"
            << "  --execute\n"
            << "  --deadman\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::atoi(argv[2])
            : 0;

    bool execute = false;
    bool deadman = false;

    for (int i = 3; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--execute")
        {
            execute = true;
        }
        else if (arg == "--deadman")
        {
            deadman = true;
        }
    }

    constexpr float kVx =
        0.08F;

    constexpr float kVy =
        0.00F;

    constexpr float kVyaw =
        0.00F;

    constexpr uint32_t kDurationMs =
        1000;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL SUPERVISED MOTION PROBE\n"
        << "============================================================\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "execute="
        << execute
        << "\n"
        << "deadman="
        << deadman
        << "\n"
        << "test_vx="
        << kVx
        << "\n"
        << "test_vy="
        << kVy
        << "\n"
        << "test_vyaw="
        << kVyaw
        << "\n"
        << "test_duration_ms="
        << kDurationMs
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

    client.Init();

    const bool service_available =
        client.WaitForService(3000);

    if (!service_available)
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

    const int32_t initial_mode_rc =
        client.GetMode(mode);

    std::cout
        << "initial_get_mode_rc="
        << initial_mode_rc
        << std::endl;

    /*
     * Status-only path.
     */
    if (!execute)
    {
        std::cout
            << "[PASS] REAL DRY-RUN"
            << std::endl;

        std::cout
            << "motion_commands_sent=0"
            << std::endl;

        return 0;
    }

    /*
     * Explicit execute requested, but still require deadman.
     */
    if (!deadman)
    {
        std::cout
            << "[BLOCKED] --execute supplied without --deadman"
            << std::endl;

        std::cout
            << "motion_commands_sent=0"
            << std::endl;

        return 3;
    }

    std::cout
        << "Step 1: ChangeMode(kWalking)"
        << std::endl;

    const int32_t walking_rc =
        client.ChangeMode(
            booster::robot::RobotMode::kWalking);

    std::cout
        << "walking_mode_rpc_code="
        << walking_rc
        << std::endl;

    if (!RpcOk(walking_rc))
    {
        std::cerr
            << "[FAIL] ChangeMode(kWalking)"
            << std::endl;

        return 4;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(1500));

    booster::robot::b1::GetModeResponse walking_mode;

    const int32_t walking_mode_query_rc =
        client.GetMode(walking_mode);

    const bool mode_query_valid =
        RpcOk(walking_mode_query_rc);

    int current_mode = -1;

    if (mode_query_valid)
    {
        current_mode =
            static_cast<int>(
                walking_mode.mode_);
    }

    booster_t2::LocomotionCommand command;

    command.vx_mps = kVx;
    command.vy_mps = kVy;
    command.vyaw_rad_s = kVyaw;
    command.duration_ms = kDurationMs;

    booster_t2::LocomotionSupervisorContext context;

    context.enable_hardware = true;
    context.enable_commands = true;
    context.explicit_execute = execute;

    context.operator_deadman = deadman;

    context.service_available =
        service_available;

    /*
     * For this real probe, "fresh" means that the immediately
     * preceding synchronous GetMode() query succeeded.
     * A later integration layer can replace this with the
     * timestamped state monitors developed earlier.
     */
    context.state_fresh =
        mode_query_valid;

    context.mode_query_valid =
        mode_query_valid;

    context.current_mode =
        current_mode;

    booster_t2::LocomotionSupervisor supervisor;

    const auto decision =
        supervisor.evaluate(
            command,
            context);

    booster_t2::LocomotionSupervisorFormatter formatter;

    std::cout
        << formatter.toText(decision);

    if (!decision.authorized)
    {
        const int32_t stop_rc =
            Stop(client);

        std::cout
            << "blocked_stop_rpc_code="
            << stop_rc
            << std::endl;

        std::cerr
            << "[BLOCKED] Supervisor rejected movement"
            << std::endl;

        return 5;
    }

    std::cout
        << "[PASS] Supervisor authorization"
        << std::endl;

    std::cout
        << "Step 2: supervised Move()"
        << std::endl;

    const int32_t move_rc =
        client.Move(
            command.vx_mps,
            command.vy_mps,
            command.vyaw_rad_s);

    std::cout
        << "move_rpc_code="
        << move_rc
        << std::endl;

    if (!RpcOk(move_rc))
    {
        const int32_t stop_rc =
            Stop(client);

        std::cerr
            << "stop_after_move_failure_rc="
            << stop_rc
            << std::endl;

        return 6;
    }

    /*
     * Time-bounded command watchdog.
     */
    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            command.duration_ms));

    const int32_t stop_rc =
        Stop(client);

    std::cout
        << "watchdog_stop_rpc_code="
        << stop_rc
        << std::endl;

    if (!RpcOk(stop_rc))
    {
        std::cerr
            << "[FAIL] watchdog stop"
            << std::endl;

        return 7;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(500));

    std::cout
        << "Step 3: Return to kPrepare"
        << std::endl;

    const int32_t prepare_rc =
        client.ChangeMode(
            booster::robot::RobotMode::kPrepare);

    std::cout
        << "prepare_rpc_code="
        << prepare_rc
        << std::endl;

    if (!RpcOk(prepare_rc))
    {
        std::cerr
            << "[WARN] Could not return to kPrepare"
            << std::endl;

        return 8;
    }

    std::cout
        << "[PASS] supervised command accepted"
        << std::endl;

    std::cout
        << "[PASS] watchdog stop accepted"
        << std::endl;

    std::cout
        << "[PASS] returned to kPrepare"
        << std::endl;

    std::cout
        << "[PASS] Section 17 real API path"
        << std::endl;

    return 0;
}
