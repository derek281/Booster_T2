#include <iostream>

#include "booster_t2/booster_sdk_robot.hpp"

int main()
{
    booster_t2::RobotConfig config;

    config.network_interface = "";
    config.robot_name = "";
    config.domain_id = 0;

    config.enable_hardware = false;
    config.enable_commands = false;

    booster_t2::BoosterSdkRobot robot;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " BoosterSdkRobot compile-only test"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    if (!robot.initialize(config))
    {
        std::cerr
            << "[FAIL] software-only initialization"
            << std::endl;

        return 1;
    }

    if (robot.hardwareEnabled())
    {
        std::cerr
            << "[FAIL] hardware must remain disabled"
            << std::endl;

        return 1;
    }

    if (robot.sdkTransportInitialized())
    {
        std::cerr
            << "[FAIL] DDS transport must NOT initialize"
            << std::endl;

        return 1;
    }

    if (robot.isConnected())
    {
        std::cerr
            << "[FAIL] robot must not report connected"
            << std::endl;

        return 1;
    }

    if (robot.commandsEnabled())
    {
        std::cerr
            << "[FAIL] commands must remain disabled"
            << std::endl;

        return 1;
    }

    if (robot.move(0.1, 0.0, 0.0))
    {
        std::cerr
            << "[FAIL] move() bypassed command gate"
            << std::endl;

        return 1;
    }

    if (robot.stop())
    {
        std::cerr
            << "[FAIL] stop() bypassed command gate"
            << std::endl;

        return 1;
    }

    auto state = robot.getState();

    std::cout
        << "Hardware enabled: "
        << robot.hardwareEnabled()
        << std::endl;

    std::cout
        << "DDS initialized: "
        << robot.sdkTransportInitialized()
        << std::endl;

    std::cout
        << "Connected: "
        << robot.isConnected()
        << std::endl;

    std::cout
        << "Commands enabled: "
        << robot.commandsEnabled()
        << std::endl;

    std::cout
        << "Status: "
        << state.status
        << std::endl;

    std::cout
        << "[PASS] Real Booster SDK adapter compiled"
        << std::endl;

    std::cout
        << "[PASS] Hardware path remained disabled"
        << std::endl;

    std::cout
        << "[PASS] DDS was not initialized"
        << std::endl;

    std::cout
        << "[PASS] Motion commands were blocked"
        << std::endl;

    return 0;
}
