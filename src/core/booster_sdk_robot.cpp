#include "booster_t2/booster_sdk_robot.hpp"

#include <cmath>
#include <iostream>

#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/rpc/error.hpp>

namespace booster_t2 {

namespace {

bool RpcOk(int32_t code)
{
    return
        code ==
        booster::robot::kRpcStatusCodeSuccess;
}

}

BoosterSdkRobot::BoosterSdkRobot() = default;

BoosterSdkRobot::~BoosterSdkRobot()
{
    shutdown();
}

bool BoosterSdkRobot::initialize(
    const RobotConfig& config)
{
    config_ = config;

    state_.connected = false;
    state_.mode = "OFFLINE";
    state_.status = "HARDWARE_DISABLED";

    transport_initialized_ = false;
    loco_client_.reset();

    /*
     * Safe default:
     *
     * Do not create DDS transport or a vendor command client unless
     * hardware access was explicitly enabled in configuration.
     */
    if (!config_.enable_hardware)
    {
        std::cout
            << "[INFO] Booster hardware access disabled"
            << std::endl;

        std::cout
            << "[INFO] DDS transport was NOT initialized"
            << std::endl;

        return true;
    }

    if (config_.network_interface.empty())
    {
        std::cerr
            << "[BLOCKED] Booster network interface is empty"
            << std::endl;

        state_.status =
            "INVALID_NETWORK_INTERFACE";

        return false;
    }

    /*
     * Official Booster SDK transport.
     *
     * This does not itself command robot motion.
     */
    booster::robot::ChannelFactory::Instance()->Init(
        config_.domain_id,
        config_.network_interface);

    transport_initialized_ = true;

    loco_client_ =
        std::make_unique<
            booster::robot::b1::B1LocoClient>();

    loco_client_->Init();

    if (!loco_client_->WaitForService(3000))
    {
        std::cerr
            << "[BLOCKED] B1LocoClient service unavailable"
            << std::endl;

        state_.connected = false;
        state_.mode = "OFFLINE";
        state_.status = "LOCO_SERVICE_UNAVAILABLE";

        loco_client_.reset();

        return false;
    }

    /*
     * Read the factory controller mode as the initial connectivity
     * verification. No mode transition is requested here.
     */
    booster::robot::b1::GetModeResponse mode;

    const int32_t mode_rc =
        loco_client_->GetMode(mode);

    if (!RpcOk(mode_rc))
    {
        std::cerr
            << "[BLOCKED] Initial GetMode() failed: "
            << mode_rc
            << std::endl;

        state_.connected = false;
        state_.mode = "UNKNOWN";
        state_.status = "MODE_QUERY_FAILED";

        loco_client_.reset();

        return false;
    }

    state_.connected = true;

    state_.mode =
        std::to_string(
            static_cast<int>(
                mode.mode_));

    state_.status =
        config_.enable_commands
            ? "CONNECTED_COMMANDS_CONFIGURED"
            : "CONNECTED_READ_ONLY";

    std::cout
        << "[PASS] Booster B1LocoClient connected"
        << std::endl;

    std::cout
        << "[INFO] Physical command configuration: "
        << (
            config_.enable_commands
                ? "enabled"
                : "disabled")
        << std::endl;

    return true;
}

bool BoosterSdkRobot::isConnected() const
{
    return state_.connected;
}

RobotState BoosterSdkRobot::getState() const
{
    return state_;
}

void BoosterSdkRobot::shutdown()
{
    /*
     * Do not invent a vendor DDS shutdown primitive.
     *
     * The current local SDK contract used by this project establishes
     * ChannelFactory::Init(), but this stage does not claim a matching
     * transport teardown API.
     *
     * Dropping the command client prevents further calls through this
     * adapter. Process-global DDS ownership remains a process-lifecycle
     * concern.
     */
    loco_client_.reset();

    state_.connected = false;

    if (transport_initialized_)
    {
        transport_initialized_ = false;
    }

    if (state_.status != "HARDWARE_DISABLED")
    {
        state_.status = "SHUTDOWN";
    }
}

bool BoosterSdkRobot::commandsEnabled() const
{
    return
        config_.enable_hardware &&
        config_.enable_commands &&
        transport_initialized_ &&
        state_.connected &&
        static_cast<bool>(loco_client_);
}

bool BoosterSdkRobot::stop()
{
    if (!commandsEnabled())
    {
        std::cerr
            << "[BLOCKED] stop(): Booster command interface disabled"
            << std::endl;

        return false;
    }

    /*
     * Verified high-level locomotion stop contract:
     *
     * zero velocity through B1LocoClient::Move().
     *
     * No LowCmd, MotorCmd, joint or torque command is used.
     */
    const int32_t rc =
        loco_client_->Move(
            0.0F,
            0.0F,
            0.0F);

    if (!RpcOk(rc))
    {
        std::cerr
            << "[FAIL] Booster stop Move(0,0,0) rc="
            << rc
            << std::endl;

        return false;
    }

    return true;
}

bool BoosterSdkRobot::move(
    double vx,
    double vy,
    double vyaw)
{
    if (!commandsEnabled())
    {
        std::cerr
            << "[BLOCKED] move(): Booster command interface disabled"
            << std::endl;

        return false;
    }

    if (
        !std::isfinite(vx) ||
        !std::isfinite(vy) ||
        !std::isfinite(vyaw))
    {
        std::cerr
            << "[BLOCKED] move(): non-finite velocity"
            << std::endl;

        return false;
    }

    /*
     * Thin official SDK adapter only.
     *
     * Authorization, deadman, command limits and watchdog logic belong
     * to the supervisory layers above this class.
     *
     * Do NOT add:
     *   LowCmd
     *   MotorCmd
     *   joint commands
     *   torque control
     *   gait generation
     *   balance control
     */
    const int32_t rc =
        loco_client_->Move(
            static_cast<float>(vx),
            static_cast<float>(vy),
            static_cast<float>(vyaw));

    if (!RpcOk(rc))
    {
        std::cerr
            << "[FAIL] Booster Move() rc="
            << rc
            << std::endl;

        /*
         * Best-effort high-level stop after a rejected/failed Move().
         */
        const int32_t stop_rc =
            loco_client_->Move(
                0.0F,
                0.0F,
                0.0F);

        std::cerr
            << "[INFO] stop-after-failure rc="
            << stop_rc
            << std::endl;

        return false;
    }

    return true;
}

bool BoosterSdkRobot::hardwareEnabled() const
{
    return config_.enable_hardware;
}

bool BoosterSdkRobot::sdkTransportInitialized() const
{
    return transport_initialized_;
}

const RobotConfig& BoosterSdkRobot::config() const
{
    return config_;
}

}  // namespace booster_t2
