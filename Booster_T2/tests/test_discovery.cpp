#include <iostream>
#include <string>

#include "booster_t2/discovery_formatter.hpp"
#include "booster_t2/discovery_service.hpp"
#include "booster_t2/identity_store.hpp"

int main()
{
    booster_t2::DiscoveryService service;

    /*
     * MOCK DISCOVERY
     */

    booster_t2::DiscoveryOptions mock_options;

    mock_options.network_interface =
        "mock0";

    mock_options.robot_name =
        "test_booster_t2";

    mock_options.domain_id = 0;

    mock_options.timeout_ms = 3000;

    mock_options.enable_hardware = false;

    auto mock =
        service.discover(
            booster_t2::StartupProfile::MOCK,
            mock_options);

    std::cout
        << "mock.status="
        << booster_t2::discoveryStatusToString(
            mock.status)
        << std::endl;

    if (
        mock.status !=
        booster_t2::DiscoveryStatus::FOUND)
    {
        std::cerr
            << "[FAIL] mock discovery"
            << std::endl;

        return 1;
    }

    if (!mock.robot.valid)
    {
        std::cerr
            << "[FAIL] mock identity invalid"
            << std::endl;

        return 1;
    }

    if (mock.robot.model != "T2")
    {
        std::cerr
            << "[FAIL] mock model"
            << std::endl;

        return 1;
    }

    /*
     * IDENTITY STORE
     */

    booster_t2::IdentityStore identity_store;

    identity_store.update(
        mock.robot);

    if (!identity_store.valid())
    {
        std::cerr
            << "[FAIL] identity store"
            << std::endl;

        return 1;
    }

    auto identity =
        identity_store.snapshot();

    std::cout
        << "identity.model="
        << identity.model
        << std::endl;

    /*
     * TIMEOUT
     */

    booster_t2::DiscoveryOptions timeout_options;

    timeout_options.timeout_ms = 0;

    auto timeout =
        service.discover(
            booster_t2::StartupProfile::MOCK,
            timeout_options);

    std::cout
        << "timeout.status="
        << booster_t2::discoveryStatusToString(
            timeout.status)
        << std::endl;

    if (
        timeout.status !=
        booster_t2::DiscoveryStatus::TIMEOUT)
    {
        std::cerr
            << "[FAIL] timeout"
            << std::endl;

        return 1;
    }

    /*
     * REAL READ-ONLY
     */

    booster_t2::DiscoveryOptions real_options;

    real_options.enable_hardware =
        false;

    auto real =
        service.discover(
            booster_t2::StartupProfile::REAL_READONLY,
            real_options);

    std::cout
        << "real-readonly.status="
        << booster_t2::discoveryStatusToString(
            real.status)
        << std::endl;

    if (
        real.status !=
        booster_t2::DiscoveryStatus::HARDWARE_PENDING)
    {
        std::cerr
            << "[FAIL] real-readonly gate"
            << std::endl;

        return 1;
    }

    /*
     * REAL COMMAND
     */

    auto command =
        service.discover(
            booster_t2::StartupProfile::REAL_COMMAND,
            real_options);

    std::cout
        << "real-command.status="
        << booster_t2::discoveryStatusToString(
            command.status)
        << std::endl;

    if (
        command.status !=
        booster_t2::DiscoveryStatus::CONFIG_ERROR)
    {
        std::cerr
            << "[FAIL] real-command discovery gate"
            << std::endl;

        return 1;
    }

    /*
     * JSON
     */

    booster_t2::DiscoveryFormatter formatter;

    auto json =
        formatter.toJson(mock);

    std::cout
        << json
        << std::endl;

    if (
        json.find("\"model\":\"T2\"")
        == std::string::npos)
    {
        std::cerr
            << "[FAIL] discovery JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] mock discovery"
        << std::endl;

    std::cout
        << "[PASS] identity store"
        << std::endl;

    std::cout
        << "[PASS] timeout detection"
        << std::endl;

    std::cout
        << "[PASS] real-readonly hardware gate"
        << std::endl;

    std::cout
        << "[PASS] real-command discovery blocked"
        << std::endl;

    std::cout
        << "[PASS] Section 06"
        << std::endl;

    return 0;
}
