#include <iostream>
#include <string>

#include "booster_t2/application.hpp"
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
            << "configuration error: "
            << error
            << std::endl;

        return 1;
    }

    booster_t2::ApplicationFactory factory;

    auto app =
        factory.create(config);

    std::cout
        << "profile="
        << booster_t2::toString(app.profile)
        << std::endl;

    std::cout
        << "startup_status="
        << booster_t2::toString(app.status)
        << std::endl;

    std::cout
        << "message="
        << app.message
        << std::endl;

    std::cout
        << "robot_backend="
        << (app.robot ? "created" : "not-created")
        << std::endl;

    std::cout
        << "command_interface="
        << (app.command ? "available" : "not-available")
        << std::endl;

    if (app.command)
    {
        std::cout
            << "commands_enabled="
            << app.command->commandsEnabled()
            << std::endl;
    }

    /*
     * Exit codes:
     *
     * 0 = usable now
     * 2 = hardware pending
     * 3 = real command blocked
     */

    switch (app.status)
    {
        case booster_t2::StartupStatus::READY:
            return 0;

        case booster_t2::StartupStatus::HARDWARE_PENDING:
            return 2;

        case booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED:
            return 3;

        default:
            return 1;
    }
}
