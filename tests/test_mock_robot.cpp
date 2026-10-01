#include <iostream>

#include "booster_t2/mock_robot.hpp"

int main()
{
    booster_t2::RobotConfig config;

    config.enable_hardware = false;
    config.enable_commands = false;

    booster_t2::MockRobot robot;

    if (!robot.initialize(config))
    {
        std::cerr << "[FAIL] initialize" << std::endl;
        return 1;
    }

    if (!robot.isConnected())
    {
        std::cerr << "[FAIL] connection state" << std::endl;
        return 1;
    }

    const auto state = robot.getState();

    std::cout << "Connected: "
              << state.connected
              << std::endl;

    std::cout << "Mode: "
              << state.mode
              << std::endl;

    std::cout << "Battery: "
              << state.battery.percentage
              << std::endl;

    if (robot.commandsEnabled())
    {
        std::cerr
            << "[FAIL] commands must be disabled"
            << std::endl;

        return 1;
    }

    if (robot.move(0.2, 0.0, 0.0))
    {
        std::cerr
            << "[FAIL] move accepted while commands disabled"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] command gate blocks motion"
        << std::endl;

    robot.shutdown();

    std::cout
        << "[PASS] Section 05-02 mock wrapper"
        << std::endl;

    return 0;
}
