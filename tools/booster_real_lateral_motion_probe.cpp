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
    }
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
            << " <network_interface> [domain_id] [--execute]\n";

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

    constexpr float kTestSpeed =
        0.10F;

    constexpr int kMoveDurationMs =
        1000;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL LATERAL MOTION PROBE\n"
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
        << "test_speed_mps="
        << kTestSpeed
        << "\n"
        << "test_duration_ms="
        << kMoveDurationMs
        << "\n"
        << "development_direction_mapping=+vy LEFT / -vy RIGHT\n"
        << "direction_mapping_physical_validation=pending\n"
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
     * +vy intended LEFT.
     */
    std::cout
        << "Step 2: Move intended LEFT (+vy)"
        << std::endl;

    const int32_t left_rc =
        client.Move(
            0.0F,
            +kTestSpeed,
            0.0F);

    std::cout
        << "left_rpc_code="
        << left_rc
        << std::endl;

    if (!RpcOk(left_rc))
    {
        const int32_t stop_rc =
            client.Move(
                0.0F,
                0.0F,
                0.0F);

        std::cerr
            << "stop_after_left_failure_rc="
            << stop_rc
            << std::endl;

        return 4;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kMoveDurationMs));

    const int32_t left_stop_rc =
        client.Move(
            0.0F,
            0.0F,
            0.0F);

    std::cout
        << "left_stop_rpc_code="
        << left_stop_rc
        << std::endl;

    if (!RpcOk(left_stop_rc))
    {
        std::cerr
            << "[FAIL] left stop"
            << std::endl;

        return 5;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(1500));

    /*
     * Development convention:
     * -vy intended RIGHT.
     */
    std::cout
        << "Step 3: Move intended RIGHT (-vy)"
        << std::endl;

    const int32_t right_rc =
        client.Move(
            0.0F,
            -kTestSpeed,
            0.0F);

    std::cout
        << "right_rpc_code="
        << right_rc
        << std::endl;

    if (!RpcOk(right_rc))
    {
        const int32_t stop_rc =
            client.Move(
                0.0F,
                0.0F,
                0.0F);

        std::cerr
            << "stop_after_right_failure_rc="
            << stop_rc
            << std::endl;

        return 6;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kMoveDurationMs));

    const int32_t right_stop_rc =
        client.Move(
            0.0F,
            0.0F,
            0.0F);

    std::cout
        << "right_stop_rpc_code="
        << right_stop_rc
        << std::endl;

    if (!RpcOk(right_stop_rc))
    {
        std::cerr
            << "[FAIL] right stop"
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
        << "[PASS] intended-left Move() accepted"
        << std::endl;

    std::cout
        << "[PASS] intended-left stop accepted"
        << std::endl;

    std::cout
        << "[PASS] intended-right Move() accepted"
        << std::endl;

    std::cout
        << "[PASS] intended-right stop accepted"
        << std::endl;

    std::cout
        << "[PASS] returned to kPrepare"
        << std::endl;

    std::cout
        << "[IMPORTANT] Physically confirm whether +vy is LEFT."
        << std::endl;

    std::cout
        << "[PASS] Section 14 real API path"
        << std::endl;

    return 0;
}
