#pragma once

#include <string>

#include "booster_t2/robot_config.hpp"

namespace booster_t2 {

enum class StartupProfile
{
    MOCK = 0,
    REAL_READONLY,
    REAL_COMMAND,
    UNKNOWN
};

const char* toString(StartupProfile profile);

StartupProfile profileFromString(
    const std::string& value);

struct ProfileConfig
{
    StartupProfile profile =
        StartupProfile::UNKNOWN;

    RobotConfig robot;
};

}  // namespace booster_t2
