#include <iostream>
#include <string>

#include "booster_t2/config_loader.hpp"

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cerr
            << "Usage: "
            << argv[0]
            << " <mock|real-readonly|real-command>"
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
            << "Unknown profile: "
            << argv[1]
            << std::endl;

        return 1;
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

    std::cout
        << "profile="
        << booster_t2::toString(config.profile)
        << std::endl;

    std::cout
        << "domain_id="
        << config.robot.domain_id
        << std::endl;

    std::cout
        << "network_interface="
        << config.robot.network_interface
        << std::endl;

    std::cout
        << "robot_name="
        << config.robot.robot_name
        << std::endl;

    std::cout
        << "enable_hardware="
        << config.robot.enable_hardware
        << std::endl;

    std::cout
        << "enable_commands="
        << config.robot.enable_commands
        << std::endl;

    if (
        profile ==
        booster_t2::StartupProfile::REAL_COMMAND)
    {
        std::cout
            << "status=PENDING_REAL_ROBOT_VALIDATION"
            << std::endl;
    }

    return 0;
}
