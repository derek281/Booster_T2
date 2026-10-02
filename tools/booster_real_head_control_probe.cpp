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
            << "  service/status only\n\n"
            << "Physical head motion:\n"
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
     * Application development-test targets only.
     *
     * They are intentionally small and are NOT claimed
     * to be T2 mechanical limits.
     */
    constexpr float kTestPitch =
        0.10F;

    constexpr float kTestYaw =
        0.15F;

    constexpr int kMoveTimeMs =
        1000;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL HEAD CONTROL PROBE\n"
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
        << "test_pitch_rad="
        << kTestPitch
        << "\n"
        << "test_yaw_rad="
        << kTestYaw
        << "\n"
        << "test_time_ms="
        << kMoveTimeMs
        << "\n"
        << "t2_head_support_physical_validation=pending\n"
        << "zero_angle_physical_reference_validation=pending\n"
        << "hardware_head_limits=unknown_from_current_inspection\n"
        << "low_level_publishers=0\n"
        << "joint_ctrl_used=false\n"
        << "custom_head_controller=false\n"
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

    booster::robot::b1::GetModeResponse mode;

    const int32_t mode_rc =
        client.GetMode(mode);

    std::cout
        << "get_mode_rpc_code="
        << mode_rc
        << std::endl;

    if (RpcOk(mode_rc))
    {
        std::cout
            << "current_mode="
            << static_cast<int>(
                   mode.mode_)
            << std::endl;
    }

    if (!execute)
    {
        std::cout
            << "[PASS] REAL DRY-RUN"
            << std::endl;

        std::cout
            << "head_commands_sent=0"
            << std::endl;

        return 0;
    }

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " PHYSICAL HEAD TEST ENABLED"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    /*
     * No mode switch is performed here.
     *
     * Current local inspection did not establish a required
     * robot mode for RotateHeadWithTime().
     */
    std::cout
        << "Step 1: RotateHeadWithTime(test target)"
        << std::endl;

    const int32_t test_rc =
        client.RotateHeadWithTime(
            kTestPitch,
            kTestYaw,
            kMoveTimeMs);

    std::cout
        << "test_head_rpc_code="
        << test_rc
        << std::endl;

    if (!RpcOk(test_rc))
    {
        std::cerr
            << "[FAIL] RotateHeadWithTime test target"
            << std::endl;

        return 3;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kMoveTimeMs + 500));

    /*
     * Command zero angles.
     *
     * We do NOT label this physically "center" until the
     * actual T2 zero-angle reference is observed.
     */
    std::cout
        << "Step 2: RotateHeadWithTime(0,0)"
        << std::endl;

    const int32_t zero_rc =
        client.RotateHeadWithTime(
            0.0F,
            0.0F,
            kMoveTimeMs);

    std::cout
        << "zero_angle_rpc_code="
        << zero_rc
        << std::endl;

    if (!RpcOk(zero_rc))
    {
        std::cerr
            << "[FAIL] zero-angle head command"
            << std::endl;

        return 4;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kMoveTimeMs + 500));

    std::cout
        << "[PASS] test head target accepted"
        << std::endl;

    std::cout
        << "[PASS] zero-angle command accepted"
        << std::endl;

    std::cout
        << "[IMPORTANT] Verify physical pitch/yaw directions."
        << std::endl;

    std::cout
        << "[IMPORTANT] Verify physical zero-angle reference."
        << std::endl;

    std::cout
        << "[PASS] Section 18 real API path"
        << std::endl;

    return 0;
}
