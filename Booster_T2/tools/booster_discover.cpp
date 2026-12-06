#include <iostream>
#include <string>

#include "booster_t2/config_loader.hpp"
#include "booster_t2/discovery_formatter.hpp"
#include "booster_t2/discovery_service.hpp"

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cerr
            << "Usage: "
            << argv[0]
            << " <mock|real-readonly|real-command> [--json]"
            << std::endl;

        return 1;
    }

    const auto profile =
        booster_t2::profileFromString(
            argv[1]);

    if (
        profile ==
        booster_t2::StartupProfile::UNKNOWN)
    {
        std::cerr
            << "Unknown profile"
            << std::endl;

        return 1;
    }

    bool json_output = false;

    for (int i = 2; i < argc; ++i)
    {
        if (
            std::string(argv[i]) ==
            "--json")
        {
            json_output = true;
        }
    }

    booster_t2::ConfigLoader loader;

    booster_t2::ProfileConfig config;

    std::string error;

    if (!loader.load(
            "../config/booster_profiles.conf",
            profile,
            config,
            error))
    {
        std::cerr
            << error
            << std::endl;

        return 1;
    }

    booster_t2::DiscoveryOptions options;

    options.network_interface =
        config.robot.network_interface;

    options.robot_name =
        config.robot.robot_name;

    options.domain_id =
        config.robot.domain_id;

    options.timeout_ms =
        3000;

    /*
     * CRITICAL:
     *
     * Real hardware discovery remains disabled
     * in the current development environment.
     */

    options.enable_hardware =
        false;

    booster_t2::DiscoveryService service;

    auto result =
        service.discover(
            profile,
            options);

    booster_t2::DiscoveryFormatter formatter;

    if (json_output)
    {
        std::cout
            << formatter.toJson(result)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(result);
    }

    switch (result.status)
    {
        case booster_t2::DiscoveryStatus::FOUND:
            return 0;

        case booster_t2::DiscoveryStatus::HARDWARE_PENDING:
            return 2;

        case booster_t2::DiscoveryStatus::TIMEOUT:
            return 3;

        case booster_t2::DiscoveryStatus::NOT_FOUND:
            return 4;

        default:
            return 1;
    }
}
