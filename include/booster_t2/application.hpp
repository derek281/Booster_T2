#pragma once

#include <memory>
#include <string>

#include "booster_t2/command_interface.hpp"
#include "booster_t2/profile.hpp"
#include "booster_t2/robot_interface.hpp"

namespace booster_t2 {

enum class StartupStatus
{
    READY = 0,
    HARDWARE_PENDING,
    COMMAND_PROFILE_BLOCKED,
    CONFIG_ERROR,
    INITIALIZATION_ERROR
};

const char* toString(
    StartupStatus status);

struct ApplicationContext
{
    StartupStatus status =
        StartupStatus::CONFIG_ERROR;

    StartupProfile profile =
        StartupProfile::UNKNOWN;

    ProfileConfig config;

    std::unique_ptr<RobotInterface> robot;

    CommandInterface* command = nullptr;

    std::string message;
};

class ApplicationFactory
{
public:
    ApplicationContext create(
        const ProfileConfig& config) const;
};

}  // namespace booster_t2
