#include <iostream>

#include "booster_t2/mock_state_source.hpp"
#include "booster_t2/state_store.hpp"

int main()
{
    booster_t2::StateStore store;

    booster_t2::MockStateSource source(store);

    source.publishTestState();

    const auto state = store.snapshot();

    std::cout
        << "Connected: "
        << state.connected
        << std::endl;

    std::cout
        << "Mode: "
        << state.mode
        << std::endl;

    std::cout
        << "Status: "
        << state.status
        << std::endl;

    std::cout
        << "IMU valid: "
        << state.imu.valid
        << std::endl;

    std::cout
        << "Battery valid: "
        << state.battery.valid
        << std::endl;

    std::cout
        << "Battery: "
        << state.battery.percentage
        << "%"
        << std::endl;

    std::cout
        << "Odometry valid: "
        << state.odom.valid
        << std::endl;

    std::cout
        << "Fall state: "
        << state.fall.state
        << std::endl;

    std::cout
        << "Remote valid: "
        << state.remote_controller.valid
        << std::endl;

    std::cout
        << "Joint count: "
        << state.joints.size()
        << std::endl;

    if (!state.connected)
    {
        std::cerr
            << "[FAIL] connected"
            << std::endl;

        return 1;
    }

    if (!state.imu.valid)
    {
        std::cerr
            << "[FAIL] IMU"
            << std::endl;

        return 1;
    }

    if (!state.battery.valid)
    {
        std::cerr
            << "[FAIL] battery"
            << std::endl;

        return 1;
    }

    if (!state.odom.valid)
    {
        std::cerr
            << "[FAIL] odometry"
            << std::endl;

        return 1;
    }

    if (!state.fall.valid)
    {
        std::cerr
            << "[FAIL] fall state"
            << std::endl;

        return 1;
    }

    if (!state.remote_controller.valid)
    {
        std::cerr
            << "[FAIL] remote controller"
            << std::endl;

        return 1;
    }

    if (state.joints.size() != 31)
    {
        std::cerr
            << "[FAIL] expected 31 mock joints"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] Section 05-04 read-only state layer"
        << std::endl;

    return 0;
}
