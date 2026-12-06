#include "booster_t2/application.hpp"

#include <memory>

#include "booster_t2/booster_sdk_robot.hpp"
#include "booster_t2/mock_robot.hpp"

namespace booster_t2 {

const char* toString(
    StartupStatus status)
{
    switch (status)
    {
        case StartupStatus::READY:
            return "READY";

        case StartupStatus::HARDWARE_PENDING:
            return "HARDWARE_PENDING";

        case StartupStatus::COMMAND_PROFILE_BLOCKED:
            return "COMMAND_PROFILE_BLOCKED";

        case StartupStatus::CONFIG_ERROR:
            return "CONFIG_ERROR";

        case StartupStatus::INITIALIZATION_ERROR:
            return "INITIALIZATION_ERROR";
    }

    return "UNKNOWN";
}

ApplicationContext ApplicationFactory::create(
    const ProfileConfig& config) const
{
    ApplicationContext context;

    context.profile = config.profile;
    context.config = config;

    /*
     * MOCK
     *
     * Fully available during development.
     */
    if (
        config.profile ==
        StartupProfile::MOCK)
    {
        auto robot =
            std::make_unique<MockRobot>();

        if (!robot->initialize(config.robot))
        {
            context.status =
                StartupStatus::INITIALIZATION_ERROR;

            context.message =
                "MockRobot initialization failed";

            return context;
        }

        context.command =
            dynamic_cast<CommandInterface*>(
                robot.get());

        context.robot =
            std::move(robot);

        context.status =
            StartupStatus::READY;

        context.message =
            "Mock backend initialized";

        return context;
    }

    /*
     * REAL READ-ONLY
     *
     * We recognize the profile, but we intentionally
     * do NOT initialize Booster DDS because no physical
     * T2 is currently available.
     */
    if (
        config.profile ==
        StartupProfile::REAL_READONLY)
    {
        auto robot =
            std::make_unique<BoosterSdkRobot>();

        /*
         * Do NOT call robot->initialize() yet.
         *
         * Current BoosterSdkRobot initialization with
         * enable_hardware=true is intentionally the
         * hardware-pending path.
         */

        context.command =
            dynamic_cast<CommandInterface*>(
                robot.get());

        context.robot =
            std::move(robot);

        context.status =
            StartupStatus::HARDWARE_PENDING;

        context.message =
            "Physical Booster T2 required for real-readonly startup";

        return context;
    }

    /*
     * REAL COMMAND
     *
     * Stronger gate:
     *
     * this profile must not even initialize the real
     * robot backend until physical read-only validation
     * has passed.
     */
    if (
        config.profile ==
        StartupProfile::REAL_COMMAND)
    {
        context.status =
            StartupStatus::COMMAND_PROFILE_BLOCKED;

        context.message =
            "real-command is blocked until physical Booster T2 validation";

        return context;
    }

    context.status =
        StartupStatus::CONFIG_ERROR;

    context.message =
        "Unknown startup profile";

    return context;
}

}  // namespace booster_t2
