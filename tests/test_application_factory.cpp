#include <iostream>
#include <string>

#include "booster_t2/application.hpp"
#include "booster_t2/config_loader.hpp"

int main()
{
    const std::string config_path =
        "../config/booster_profiles.conf";

    booster_t2::ConfigLoader loader;

    booster_t2::ApplicationFactory factory;

    /*
     * --------------------------------------------------------
     * MOCK
     * --------------------------------------------------------
     */

    booster_t2::ProfileConfig mock_config;

    std::string error;

    if (!loader.load(
            config_path,
            booster_t2::StartupProfile::MOCK,
            mock_config,
            error))
    {
        std::cerr
            << "[FAIL] mock config: "
            << error
            << std::endl;

        return 1;
    }

    auto mock =
        factory.create(mock_config);

    std::cout
        << "mock.status="
        << booster_t2::toString(mock.status)
        << std::endl;

    std::cout
        << "mock.message="
        << mock.message
        << std::endl;

    if (
        mock.status !=
        booster_t2::StartupStatus::READY)
    {
        std::cerr
            << "[FAIL] mock backend not READY"
            << std::endl;

        return 1;
    }

    if (!mock.robot)
    {
        std::cerr
            << "[FAIL] mock robot missing"
            << std::endl;

        return 1;
    }

    if (!mock.robot->isConnected())
    {
        std::cerr
            << "[FAIL] mock robot not connected"
            << std::endl;

        return 1;
    }

    /*
     * Commands exist as an interface,
     * but mock profile disables them.
     */

    if (!mock.command)
    {
        std::cerr
            << "[FAIL] mock command interface missing"
            << std::endl;

        return 1;
    }

    if (mock.command->commandsEnabled())
    {
        std::cerr
            << "[FAIL] mock commands unexpectedly enabled"
            << std::endl;

        return 1;
    }

    /*
     * --------------------------------------------------------
     * REAL READ-ONLY
     * --------------------------------------------------------
     */

    booster_t2::ProfileConfig readonly_config;

    error.clear();

    if (!loader.load(
            config_path,
            booster_t2::StartupProfile::REAL_READONLY,
            readonly_config,
            error))
    {
        std::cerr
            << "[FAIL] readonly config: "
            << error
            << std::endl;

        return 1;
    }

    auto readonly =
        factory.create(readonly_config);

    std::cout
        << "real-readonly.status="
        << booster_t2::toString(readonly.status)
        << std::endl;

    std::cout
        << "real-readonly.message="
        << readonly.message
        << std::endl;

    if (
        readonly.status !=
        booster_t2::StartupStatus::HARDWARE_PENDING)
    {
        std::cerr
            << "[FAIL] real-readonly must be pending"
            << std::endl;

        return 1;
    }

    if (!readonly.robot)
    {
        std::cerr
            << "[FAIL] readonly adapter missing"
            << std::endl;

        return 1;
    }

    if (readonly.robot->isConnected())
    {
        std::cerr
            << "[FAIL] readonly robot must not be connected"
            << std::endl;

        return 1;
    }

    if (!readonly.command)
    {
        std::cerr
            << "[FAIL] readonly command interface missing"
            << std::endl;

        return 1;
    }

    if (readonly.command->commandsEnabled())
    {
        std::cerr
            << "[FAIL] readonly commands enabled"
            << std::endl;

        return 1;
    }

    /*
     * --------------------------------------------------------
     * REAL COMMAND
     * --------------------------------------------------------
     */

    booster_t2::ProfileConfig command_config;

    error.clear();

    if (!loader.load(
            config_path,
            booster_t2::StartupProfile::REAL_COMMAND,
            command_config,
            error))
    {
        std::cerr
            << "[FAIL] command config: "
            << error
            << std::endl;

        return 1;
    }

    auto command =
        factory.create(command_config);

    std::cout
        << "real-command.status="
        << booster_t2::toString(command.status)
        << std::endl;

    std::cout
        << "real-command.message="
        << command.message
        << std::endl;

    if (
        command.status !=
        booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED)
    {
        std::cerr
            << "[FAIL] real-command was not blocked"
            << std::endl;

        return 1;
    }

    if (command.robot)
    {
        std::cerr
            << "[FAIL] real-command created hardware backend"
            << std::endl;

        return 1;
    }

    if (command.command)
    {
        std::cerr
            << "[FAIL] real-command exposed command interface"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] mock backend selected"
        << std::endl;

    std::cout
        << "[PASS] real-readonly marked hardware pending"
        << std::endl;

    std::cout
        << "[PASS] real-command completely blocked"
        << std::endl;

    std::cout
        << "[PASS] Section 05-08 application factory"
        << std::endl;

    return 0;
}
