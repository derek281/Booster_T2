#pragma once

#include <string>

#include "booster_t2/robot_mode_status.hpp"

namespace booster_t2 {

class ModeStatusFormatter
{
public:
    std::string toText(
        const RobotModeStatus& status) const;

    std::string toJson(
        const RobotModeStatus& status) const;
};

}  // namespace booster_t2
