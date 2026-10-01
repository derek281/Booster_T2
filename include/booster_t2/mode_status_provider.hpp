#pragma once

#include "booster_t2/robot_mode_status.hpp"

namespace booster_t2 {

class ModeStatusProvider
{
public:
    virtual ~ModeStatusProvider() = default;

    virtual RobotModeStatus query() = 0;

    virtual const char* backendName() const = 0;
};

}  // namespace booster_t2
