#include <chrono>
#include <cstdlib>
#include <iostream>
#include <string>
#include <thread>

#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/rpc/error.hpp>

namespace {

bool RpcOk(int32_t code)
{
    return
        code ==
        booster::robot::kRpcStatusCodeSuccess;
}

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

    if (RpcOk(mode_rc))
    {
        std::cout
            << prefix
            << ".mode="
            << static_cast<int>(
                   mode.mode_)
            << std::endl;
    }

    std::cout
        << prefix
        << ".get_status_rc="
        << status_rc
        << std::endl;

    if (RpcOk(status_rc))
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

bool StopRobot(
    booster::robot::b1::B1LocoClient& client,
    const std::string& label)
{
    const int32_t rc =
        client.Move(
            0.0F,
            0.0F,
            0.0F);

    std::cout
        << label
        << "_stop_rpc_code="
        << rc
        << std::endl;

    return RpcOk(rc);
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
            << " <network_interface> [domain_id] [--execute]\n\n"
            << "Default:\n"
            << "  status-only; no turning command\n\n"
            << "Physical test:\n"
            << "  add --execute\n";

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::atoi(argv[2])
            : 0;

    bool execute = false;

    for (int i = 3; i < argc; ++i)
    {
        if (
            std::string(argv[i]) ==
            "--execute")
        {
            execute = true;
        }
    }

    /*
     * Development test only.
     * Not asserted as the robot's maximum yaw rate.
     */
    constexpr float kTestYawRate =
        0.20F;

    constexpr int kTurnDurationMs =
        1000;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL TURNING MOTION PROBE\n"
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
        << "test_yaw_rate_rad_s="
        << kTestYawRate
        << "\n"
        << "test_duration_ms="
        << kTurnDurationMs
        << "\n"
        << "development_mapping=+vyaw LEFT_CCW / -vyaw RIGHT_CW\n"
        << "physical_mapping_validation=pending\n"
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
            << "[PASS] REAL DRY-RUN"
            << std::endl;

        std::cout
            << "motion_commands_sent=0"
            << std::endl;

        return 0;
    }

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " PHYSICAL TURNING ENABLED"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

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

        return 3;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(1500));

    PrintStatus(
        client,
        "walking");

    /*
     * Development convention:
     * +vyaw intended LEFT / CCW.
     */
    std::cout
        << "Step 2: intended LEFT / CCW (+vyaw)"
        << std::endl;

    const int32_t left_rc =
        client.Move(
            0.0F,
            0.0F,
            +kTestYawRate);

    std::cout
        << "left_turn_rpc_code="
        << left_rc
        << std::endl;

    if (!RpcOk(left_rc))
    {
        StopRobot(
            client,
            "left_failure");

        std::cerr
            << "[FAIL] intended-left turn"
            << std::endl;

        return 4;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kTurnDurationMs));

    if (!StopRobot(
            client,
            "left"))
    {
        std::cerr
            << "[FAIL] stop after left turn"
            << std::endl;

        return 5;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(1500));

    /*
     * Development convention:
     * -vyaw intended RIGHT / CW.
     */
    std::cout
        << "Step 3: intended RIGHT / CW (-vyaw)"
        << std::endl;

    const int32_t right_rc =
        client.Move(
            0.0F,
            0.0F,
            -kTestYawRate);

    std::cout
        << "right_turn_rpc_code="
        << right_rc
        << std::endl;

    if (!RpcOk(right_rc))
    {
        StopRobot(
            client,
            "right_failure");

        std::cerr
            << "[FAIL] intended-right turn"
            << std::endl;

        return 6;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kTurnDurationMs));

    if (!StopRobot(
            client,
            "right"))
    {
        std::cerr
            << "[FAIL] stop after right turn"
            << std::endl;

        return 7;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(1000));

    PrintStatus(
        client,
        "after");

    std::cout
        << "Step 4: Return to kPrepare"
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
        << "[PASS] walking mode accepted"
        << std::endl;

    std::cout
        << "[PASS] +vyaw command accepted"
        << std::endl;

    std::cout
        << "[PASS] stop after +vyaw accepted"
        << std::endl;

    std::cout
        << "[PASS] -vyaw command accepted"
        << std::endl;

    std::cout
        << "[PASS] stop after -vyaw accepted"
        << std::endl;

    std::cout
        << "[PASS] returned to kPrepare"
        << std::endl;

    std::cout
        << "[IMPORTANT] Physically confirm yaw direction signs."
        << std::endl;

    std::cout
        << "[PASS] Section 15 real API path"
        << std::endl;

    return 0;
}
