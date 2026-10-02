#pragma once

#include <string>

#include "booster_t2/keyboard_teleop.hpp"

namespace booster_t2 {

struct KeyboardTeleopDecision
{
    KeyboardTeleopEvent event;

    bool supervisor_evaluated = false;
    bool motion_authorized = false;

    bool stop_required = false;
    bool quit_requested = false;

    LocomotionSupervisorDecision
        supervisor_decision;

    std::string reason;
};

class KeyboardTeleopEvaluator
{
public:
    KeyboardTeleopDecision evaluate(
        const KeyboardTeleopEvent& event,
        const LocomotionSupervisorContext& context) const;
};

}  // namespace booster_t2
