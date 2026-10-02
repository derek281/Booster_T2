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

            << "Physical combined motion:\n"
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
     * Conservative application development values.
     * NOT asserted as T2 hardware limits.
     */
    constexpr float kVx =
        0.08F;

    constexpr float kVy =
        0.06F;

    constexpr float kVyaw =
        0.15F;

    constexpr int kDurationMs =
        1000;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL OMNIDIRECTIONAL PROBE\n"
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
        << "vy_direction_validation=pending\n"
        << "vyaw_direction_validation=pending\n"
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
        << " PHYSICAL OMNIDIRECTIONAL MOTION ENABLED"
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
     * Combined positive command.
     */
    std::cout
        << "Step 2: Combined +vx +vy +vyaw"
        << std::endl;

    const int32_t positive_rc =
        client.Move(
            +kVx,
            +kVy,
            +kVyaw);

    std::cout
        << "positive_combined_rpc_code="
        << positive_rc
        << std::endl;

    if (!RpcOk(positive_rc))
    {
        StopRobot(
            client,
            "positive_failure");

        std::cerr
            << "[FAIL] combined positive Move()"
            << std::endl;

        return 4;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kDurationMs));

    if (!StopRobot(
            client,
            "positive"))
    {
        std::cerr
            << "[FAIL] stop after combined positive"
            << std::endl;

        return 5;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(1500));

    /*
     * Combined opposite command.
     */
    std::cout
        << "Step 3: Combined -vx -vy -vyaw"
        << std::endl;

    const int32_t negative_rc =
        client.Move(
            -kVx,
            -kVy,
            -kVyaw);

    std::cout
        << "negative_combined_rpc_code="
        << negative_rc
        << std::endl;

    if (!RpcOk(negative_rc))
    {
        StopRobot(
            client,
            "negative_failure");

        std::cerr
            << "[FAIL] combined negative Move()"
            << std::endl;

        return 6;
    }

    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            kDurationMs));

    if (!StopRobot(
            client,
            "negative"))
    {
        std::cerr
            << "[FAIL] stop after combined negative"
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
        << "[PASS] combined positive Move() accepted"
        << std::endl;

    std::cout
        << "[PASS] positive stop accepted"
        << std::endl;

    std::cout
        << "[PASS] combined negative Move() accepted"
        << std::endl;

    std::cout
        << "[PASS] negative stop accepted"
        << std::endl;

    std::cout
        << "[PASS] returned to kPrepare"
        << std::endl;

    std::cout
        << "[IMPORTANT] Physically validate vy and vyaw sign conventions."
        << std::endl;

    std::cout
        << "[PASS] Section 16 real API path"
        << std::endl;

    return 0;
}
