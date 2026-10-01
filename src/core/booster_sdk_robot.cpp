#include "booster_t2/booster_sdk_robot.hpp"

#include <iostream>

#include <booster/robot/channel/channel_factory.hpp>

namespace booster_t2 {

BoosterSdkRobot::~BoosterSdkRobot()
{
    shutdown();
}

bool BoosterSdkRobot::initialize(const RobotConfig& config)
{
    config_ = config;

    state_.connected = false;
    state_.mode = "OFFLINE";
    state_.status = "HARDWARE_DISABLED";

    transport_initialized_ = false;

    /*
     * IMPORTANT:
     *
     * We deliberately DO NOT call:
     *
     * booster::robot::ChannelFactory::Instance()->Init(
     *     config_.domain_id,
     *     config_.network_interface);
     *
     * while hardware support is disabled.
     *
     * This allows this class to compile against the real Booster SDK
     * without opening DDS communication or trying to discover a robot.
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

    /*
     * REAL HARDWARE PATH
     *
     * PENDING until a physical Booster T2 is available.
     *
     * Future implementation:
     *
     * booster::robot::ChannelFactory::Instance()->Init(
     *     config_.domain_id,
     *     config_.network_interface);
     *
     * transport_initialized_ = true;
     *
     * Then initialize read-only state subscribers first.
     *
     * Do NOT initialize locomotion commands until the read-only
     * hardware acceptance tests pass.
     */

    std::cerr
        << "[PENDING] Physical Booster T2 hardware is required"
        << std::endl;

    state_.status = "HARDWARE_PENDING";

    return false;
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
    state_.connected = false;

    if (transport_initialized_)
    {
        /*
         * Future hardware shutdown / channel cleanup belongs here.
         *
         * Do not implement or validate this until the physical T2
         * communication path has been tested.
         */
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
        state_.connected;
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
     * PENDING:
     * Map this to the verified Booster high-level stop API
     * after physical-device validation.
     */

    return false;
}

bool BoosterSdkRobot::move(
    double vx,
    double vy,
    double vyaw)
{
    (void)vx;
    (void)vy;
    (void)vyaw;

    if (!commandsEnabled())
    {
        std::cerr
            << "[BLOCKED] move(): Booster command interface disabled"
            << std::endl;

        return false;
    }

    /*
     * PENDING:
     * Map this to the official high-level locomotion API.
     *
     * No direct leg-joint control will be used in this project.
     */

    return false;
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
