#pragma once

#include <string>

#include "booster_t2/gamepad_teleop.hpp"

namespace booster_t2 {

class GamepadTeleopFormatter
{
public:
    std::string toText(
        const GamepadTeleopDecision& decision) const;

    std::string toJson(
        const GamepadTeleopDecision& decision) const;
};

}  // namespace booster_t2
