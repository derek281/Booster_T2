#pragma once

#include "booster_t2/gamepad_teleop.hpp"

namespace booster_t2 {

class GamepadTeleopEvaluator
{
public:
    GamepadTeleopDecision evaluate(
        const GamepadTeleopDecision& mapped,
        const LocomotionSupervisorContext& context) const;
};

}  // namespace booster_t2
