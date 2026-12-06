#include <iostream>
#include <string>

#include "booster_t2/low_level_state_formatter.hpp"
#include "booster_t2/low_level_state_monitor.hpp"
#include "booster_t2/low_level_state_service.hpp"
#include "booster_t2/low_level_state_store.hpp"

int main()
{
    booster_t2::LowLevelStateService service;

    auto state =
        service.read(
            booster_t2::StartupProfile::MOCK);

    std::cout
        << "connected="
        << state.connected
        << std::endl;

    std::cout
        << "valid="
        << state.valid
        << std::endl;

    std::cout
        << "serial_motor_count="
        << state.serial_motors.size()
        << std::endl;

    std::cout
        << "parallel_motor_count="
        << state.parallel_motors.size()
        << std::endl;

    if (
        !state.connected ||
        !state.valid ||
        !state.imu.valid)
    {
        std::cerr
            << "[FAIL] mock LowState validity"
            << std::endl;

        return 1;
    }

    booster_t2::LowLevelStateStore store;

    store.update(state);

    auto snapshot =
        store.snapshot();

    if (
        snapshot.sequence != 1 ||
        snapshot.serial_motors.size() != 3 ||
        snapshot.parallel_motors.size() != 2)
    {
        std::cerr
            << "[FAIL] LowState store"
            << std::endl;

        return 1;
    }

    booster_t2::LowLevelStateMonitor monitor(
        1000000000ULL);

    auto fresh =
        monitor.evaluate(
            snapshot,
            1200000000ULL);

    std::cout
        << "fresh="
        << booster_t2::lowLevelStateHealthToString(
            fresh.health)
        << std::endl;

    if (
        fresh.health !=
        booster_t2::LowLevelStateHealth::OK)
    {
        std::cerr
            << "[FAIL] fresh LowState"
            << std::endl;

        return 1;
    }

    auto stale =
        monitor.evaluate(
            snapshot,
            3000000000ULL);

    std::cout
        << "stale="
        << booster_t2::lowLevelStateHealthToString(
            stale.health)
        << std::endl;

    if (
        stale.health !=
        booster_t2::LowLevelStateHealth::STALE)
    {
        std::cerr
            << "[FAIL] stale LowState"
            << std::endl;

        return 1;
    }

    auto disconnected_state =
        snapshot;

    disconnected_state.connected =
        false;

    auto disconnected =
        monitor.evaluate(
            disconnected_state,
            1200000000ULL);

    if (
        disconnected.health !=
        booster_t2::LowLevelStateHealth::DISCONNECTED)
    {
        std::cerr
            << "[FAIL] disconnected LowState"
            << std::endl;

        return 1;
    }

    booster_t2::LowLevelStateFormatter formatter;

    const auto json =
        formatter.toJson(
            snapshot,
            fresh);

    std::cout
        << json
        << std::endl;

    if (
        json.find(
            "\"serial_motor_count\":3")
            == std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON serial motor count"
            << std::endl;

        return 1;
    }

    if (
        json.find(
            "\"parallel_motor_count\":2")
            == std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON parallel motor count"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] mock LowState"
        << std::endl;

    std::cout
        << "[PASS] LowState store"
        << std::endl;

    std::cout
        << "[PASS] LowState freshness"
        << std::endl;

    std::cout
        << "[PASS] LowState stale detection"
        << std::endl;

    std::cout
        << "[PASS] LowState disconnected detection"
        << std::endl;

    std::cout
        << "[PASS] LowState JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 08"
        << std::endl;

    return 0;
}
