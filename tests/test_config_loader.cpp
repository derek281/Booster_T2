#include <iostream>
#include <string>

#include "booster_t2/config_loader.hpp"

int main()
{
    const std::string path =
        "../config/booster_profiles.conf";

    booster_t2::ConfigLoader loader;

    struct TestCase
    {
        booster_t2::StartupProfile profile;

        bool expected_hardware;

        bool expected_commands;
    };

    const TestCase cases[] =
    {
        {
            booster_t2::StartupProfile::MOCK,
            false,
            false
        },

        {
            booster_t2::StartupProfile::REAL_READONLY,
            true,
            false
        },

        {
            booster_t2::StartupProfile::REAL_COMMAND,
            true,
            true
        }
    };

    for (const auto& test : cases)
    {
        booster_t2::ProfileConfig config;

        std::string error;

        if (!loader.load(
                path,
                test.profile,
                config,
                error))
        {
            std::cerr
                << "[FAIL] "
                << booster_t2::toString(test.profile)
                << ": "
                << error
                << std::endl;

            return 1;
        }

        std::cout
            << "Profile: "
            << booster_t2::toString(config.profile)
            << std::endl;

        std::cout
            << "  hardware="
            << config.robot.enable_hardware
            << std::endl;

        std::cout
            << "  commands="
            << config.robot.enable_commands
            << std::endl;

        if (
            config.robot.enable_hardware !=
            test.expected_hardware)
        {
            std::cerr
                << "[FAIL] hardware flag"
                << std::endl;

            return 1;
        }

        if (
            config.robot.enable_commands !=
            test.expected_commands)
        {
            std::cerr
                << "[FAIL] command flag"
                << std::endl;

            return 1;
        }
    }

    std::cout
        << "[PASS] Section 05-07 profile loader"
        << std::endl;

    return 0;
}
