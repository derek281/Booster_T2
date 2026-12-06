#pragma once

#include <string>

#include "booster_t2/keyboard_teleop_evaluator.hpp"

namespace booster_t2 {

class KeyboardTeleopFormatter
{
public:
    std::string toText(
        const KeyboardTeleopDecision& decision) const;

    std::string toJson(
        const KeyboardTeleopDecision& decision) const;
};

}  // namespace booster_t2
