#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/remote_controller_formatter.hpp"
#include "booster_t2/remote_controller_monitor.hpp"
#include "booster_t2/remote_controller_service.hpp"
#include "booster_t2/remote_controller_store.hpp"
#include "booster_t2/remote_controller_validator.hpp"

int main()
{
    booster_t2::RemoteControllerService service;

    auto sample =
        service.read(
            booster_t2::StartupProfile::MOCK);

    if (!sample.connected || !sample.valid)
    {
        std::cerr
            << "[FAIL] mock controller"
            << std::endl;
        return 1;
    }

    if (sample.event != 0x600 || !sample.a)
    {
        std::cerr
            << "[FAIL] mock event/button"
            << std::endl;
        return 1;
    }

    booster_t2::RemoteControllerStore store;

    store.update(sample);

    auto snapshot =
        store.snapshot();

    if (snapshot.sequence != 1)
    {
        std::cerr
            << "[FAIL] controller store"
            << std::endl;
        return 1;
    }

    booster_t2::RemoteControllerMonitor monitor;

    auto fresh =
        monitor.evaluate(
            snapshot,
            1200000000ULL);

    if (
        fresh.health !=
        booster_t2::RemoteControllerHealth::OK)
    {
        std::cerr
            << "[FAIL] freshness"
            << std::endl;
        return 1;
    }

    auto stale =
        monitor.evaluate(
            snapshot,
            3000000000ULL);

    if (
        stale.health !=
        booster_t2::RemoteControllerHealth::STALE)
    {
        std::cerr
            << "[FAIL] stale detection"
            << std::endl;
        return 1;
    }

    auto disconnected_sample =
        snapshot;

    disconnected_sample.connected =
        false;

    auto disconnected =
        monitor.evaluate(
            disconnected_sample,
            1200000000ULL);

    if (
        disconnected.health !=
        booster_t2::RemoteControllerHealth::DISCONNECTED)
    {
        std::cerr
            << "[FAIL] disconnect detection"
            << std::endl;
        return 1;
    }

    booster_t2::RemoteControllerValidator validator;

    auto validation =
        validator.validate(snapshot);

    if (!validation.overall_valid)
    {
        std::cerr
            << "[FAIL] controller validation"
            << std::endl;
        return 1;
    }

    auto bad_range =
        snapshot;

    bad_range.lx = 9.0F;

    if (
        validator.validate(
            bad_range).overall_valid)
    {
        std::cerr
            << "[FAIL] axis range rejection"
            << std::endl;
        return 1;
    }

    auto bad_nan =
        snapshot;

    bad_nan.rx =
        std::numeric_limits<float>::quiet_NaN();

    if (
        validator.validate(
            bad_nan).overall_valid)
    {
        std::cerr
            << "[FAIL] NaN rejection"
            << std::endl;
        return 1;
    }

    booster_t2::RemoteControllerFormatter formatter;

    auto json =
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
            << "[FAIL] JSON"
            << std::endl;
        return 1;
    }

    std::cout << "[PASS] mock controller" << std::endl;
    std::cout << "[PASS] event decoding" << std::endl;
    std::cout << "[PASS] controller store" << std::endl;
    std::cout << "[PASS] freshness" << std::endl;
    std::cout << "[PASS] stale detection" << std::endl;
    std::cout << "[PASS] disconnected detection" << std::endl;
    std::cout << "[PASS] axis validation" << std::endl;
    std::cout << "[PASS] out-of-range rejection" << std::endl;
    std::cout << "[PASS] non-finite rejection" << std::endl;
    std::cout << "[PASS] controller JSON" << std::endl;
    std::cout << "[PASS] Section 11" << std::endl;

    return 0;
}
