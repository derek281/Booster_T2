#include <iostream>

#include "booster_t2/health_monitor.hpp"
#include "booster_t2/mock_state_source.hpp"
#include "booster_t2/state_store.hpp"

int main()
{
    booster_t2::StateStore store;

    booster_t2::MockStateSource source(store);

    source.publishTestState();

    booster_t2::HealthMonitor monitor;

    auto state = store.snapshot();

    const uint64_t fresh_now =
        1200000000ULL;

    auto fresh =
        monitor.evaluate(
            state,
            fresh_now);

    std::cout
        << "Fresh overall: "
        << booster_t2::toString(fresh.overall)
        << std::endl;

    std::cout
        << "Fresh IMU: "
        << booster_t2::toString(fresh.imu.status)
        << std::endl;

    std::cout
        << "Fresh battery: "
        << booster_t2::toString(fresh.battery.status)
        << std::endl;

    std::cout
        << "Fresh odometry: "
        << booster_t2::toString(fresh.odometry.status)
        << std::endl;

    std::cout
        << "Fresh joints: "
        << booster_t2::toString(fresh.joints.status)
        << std::endl;

    if (fresh.overall != booster_t2::HealthStatus::OK)
    {
        std::cerr
            << "[FAIL] fresh state should be OK"
            << std::endl;

        return 1;
    }

    const uint64_t stale_now =
        8000000000ULL;

    auto stale =
        monitor.evaluate(
            state,
            stale_now);

    std::cout
        << "Stale overall: "
        << booster_t2::toString(stale.overall)
        << std::endl;

    std::cout
        << "Stale IMU: "
        << booster_t2::toString(stale.imu.status)
        << std::endl;

    std::cout
        << "Stale battery: "
        << booster_t2::toString(stale.battery.status)
        << std::endl;

    if (stale.overall != booster_t2::HealthStatus::STALE)
    {
        std::cerr
            << "[FAIL] stale state not detected"
            << std::endl;

        return 1;
    }

    store.setConnected(false);

    state = store.snapshot();

    auto disconnected =
        monitor.evaluate(
            state,
            stale_now);

    std::cout
        << "Disconnected overall: "
        << booster_t2::toString(disconnected.overall)
        << std::endl;

    if (
        disconnected.overall !=
        booster_t2::HealthStatus::DISCONNECTED)
    {
        std::cerr
            << "[FAIL] disconnect not detected"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] Section 05-05 health monitor"
        << std::endl;

    return 0;
}
