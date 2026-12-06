#include <cmath>
#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/imu_formatter.hpp"
#include "booster_t2/imu_monitor.hpp"
#include "booster_t2/imu_service.hpp"
#include "booster_t2/imu_store.hpp"
#include "booster_t2/imu_validator.hpp"

int main()
{
    booster_t2::ImuService service;

    auto sample =
        service.read(
            booster_t2::StartupProfile::MOCK);

    if (
        !sample.connected ||
        !sample.valid)
    {
        std::cerr
            << "[FAIL] mock IMU"
            << std::endl;

        return 1;
    }

    booster_t2::ImuStore store;

    store.update(sample);

    auto snapshot =
        store.snapshot();

    if (
        snapshot.sequence != 1)
    {
        std::cerr
            << "[FAIL] IMU store"
            << std::endl;

        return 1;
    }

    booster_t2::ImuMonitor monitor(
        1000000000ULL);

    const auto fresh =
        monitor.evaluate(
            snapshot,
            1200000000ULL);

    if (
        fresh.health !=
        booster_t2::ImuHealth::OK)
    {
        std::cerr
            << "[FAIL] fresh IMU"
            << std::endl;

        return 1;
    }

    const auto stale =
        monitor.evaluate(
            snapshot,
            3000000000ULL);

    if (
        stale.health !=
        booster_t2::ImuHealth::STALE)
    {
        std::cerr
            << "[FAIL] stale IMU"
            << std::endl;

        return 1;
    }

    auto disconnected_sample =
        snapshot;

    disconnected_sample.connected =
        false;

    const auto disconnected =
        monitor.evaluate(
            disconnected_sample,
            1200000000ULL);

    if (
        disconnected.health !=
        booster_t2::ImuHealth::DISCONNECTED)
    {
        std::cerr
            << "[FAIL] disconnected IMU"
            << std::endl;

        return 1;
    }

    booster_t2::ImuValidator validator;

    const auto validation =
        validator.validate(snapshot);

    std::cout
        << "gyro_norm="
        << validation.gyro_norm
        << std::endl;

    std::cout
        << "acceleration_norm="
        << validation.acceleration_norm
        << std::endl;

    if (!validation.overall_valid)
    {
        std::cerr
            << "[FAIL] IMU validation"
            << std::endl;

        return 1;
    }

    auto invalid_sample =
        snapshot;

    invalid_sample.gyro[0] =
        std::numeric_limits<double>::quiet_NaN();

    const auto invalid_validation =
        validator.validate(
            invalid_sample);

    if (invalid_validation.overall_valid)
    {
        std::cerr
            << "[FAIL] NaN IMU rejection"
            << std::endl;

        return 1;
    }

    booster_t2::ImuFormatter formatter;

    const auto json =
        formatter.toJson(
            snapshot,
            fresh,
            validation);

    std::cout
        << json
        << std::endl;

    if (
        json.find(
            "\"validation_pass\":true")
        == std::string::npos)
    {
        std::cerr
            << "[FAIL] IMU JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] mock IMU"
        << std::endl;

    std::cout
        << "[PASS] IMU store"
        << std::endl;

    std::cout
        << "[PASS] IMU freshness"
        << std::endl;

    std::cout
        << "[PASS] IMU stale detection"
        << std::endl;

    std::cout
        << "[PASS] IMU disconnected detection"
        << std::endl;

    std::cout
        << "[PASS] IMU plausibility validation"
        << std::endl;

    std::cout
        << "[PASS] non-finite IMU rejection"
        << std::endl;

    std::cout
        << "[PASS] IMU JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 09"
        << std::endl;

    return 0;
}
