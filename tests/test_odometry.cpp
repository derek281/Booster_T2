#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/odometry_continuity.hpp"
#include "booster_t2/odometry_formatter.hpp"
#include "booster_t2/odometry_monitor.hpp"
#include "booster_t2/odometry_service.hpp"
#include "booster_t2/odometry_store.hpp"
#include "booster_t2/odometry_validator.hpp"

int main()
{
    booster_t2::OdometryService service;

    auto sample =
        service.read(
            booster_t2::StartupProfile::MOCK);

    if (
        !sample.connected ||
        !sample.valid)
    {
        std::cerr
            << "[FAIL] mock odometry"
            << std::endl;

        return 1;
    }

    booster_t2::OdometryStore store;

    store.update(sample);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.sequence != 1)
    {
        std::cerr
            << "[FAIL] odometry store"
            << std::endl;

        return 1;
    }

    booster_t2::OdometryMonitor monitor(
        1000000000ULL);

    const auto fresh =
        monitor.evaluate(
            snapshot,
            1200000000ULL);

    if (
        fresh.health !=
        booster_t2::OdometryHealth::OK)
    {
        std::cerr
            << "[FAIL] fresh odometry"
            << std::endl;

        return 1;
    }

    const auto stale =
        monitor.evaluate(
            snapshot,
            3000000000ULL);

    if (
        stale.health !=
        booster_t2::OdometryHealth::STALE)
    {
        std::cerr
            << "[FAIL] stale odometry"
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
        booster_t2::OdometryHealth::DISCONNECTED)
    {
        std::cerr
            << "[FAIL] disconnected odometry"
            << std::endl;

        return 1;
    }

    booster_t2::OdometryValidator validator;

    const auto validation =
        validator.validate(snapshot);

    if (!validation.overall_valid)
    {
        std::cerr
            << "[FAIL] odometry validation"
            << std::endl;

        return 1;
    }

    auto invalid =
        snapshot;

    invalid.x =
        std::numeric_limits<double>::quiet_NaN();

    if (
        validator.validate(
            invalid).overall_valid)
    {
        std::cerr
            << "[FAIL] non-finite odometry rejection"
            << std::endl;

        return 1;
    }

    booster_t2::OdometryContinuityChecker continuity;

    auto current =
        snapshot;

    current.x += 0.10;

    current.y += 0.05;

    current.theta += 0.02;

    const auto delta =
        continuity.compare(
            snapshot,
            current);

    std::cout
        << "dx="
        << delta.dx
        << std::endl;

    std::cout
        << "dy="
        << delta.dy
        << std::endl;

    std::cout
        << "dtheta="
        << delta.dtheta
        << std::endl;

    std::cout
        << "distance="
        << delta.distance
        << std::endl;

    if (
        !delta.valid ||
        delta.jump_detected)
    {
        std::cerr
            << "[FAIL] normal continuity"
            << std::endl;

        return 1;
    }

    auto jumped =
        snapshot;

    jumped.x += 100.0;

    const auto jump_delta =
        continuity.compare(
            snapshot,
            jumped);

    if (!jump_delta.jump_detected)
    {
        std::cerr
            << "[FAIL] jump detection"
            << std::endl;

        return 1;
    }

    booster_t2::OdometryFormatter formatter;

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
            << "[FAIL] odometry JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] mock odometry"
        << std::endl;

    std::cout
        << "[PASS] odometry store"
        << std::endl;

    std::cout
        << "[PASS] odometry freshness"
        << std::endl;

    std::cout
        << "[PASS] odometry stale detection"
        << std::endl;

    std::cout
        << "[PASS] odometry disconnected detection"
        << std::endl;

    std::cout
        << "[PASS] odometry plausibility"
        << std::endl;

    std::cout
        << "[PASS] non-finite rejection"
        << std::endl;

    std::cout
        << "[PASS] continuity check"
        << std::endl;

    std::cout
        << "[PASS] jump detection"
        << std::endl;

    std::cout
        << "[PASS] odometry JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 10"
        << std::endl;

    return 0;
}
