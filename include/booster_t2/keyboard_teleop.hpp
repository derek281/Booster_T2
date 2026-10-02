#pragma once

#include <cstdint>
#include <string>

#include "booster_t2/locomotion_supervisor.hpp"

namespace booster_t2 {

enum class KeyboardTeleopAction
{
    INVALID = 0,
    MOVE,
    STOP,
    QUIT
};

struct KeyboardTeleopConfig
{
    float forward_speed_mps = 0.08F;
    float lateral_speed_mps = 0.06F;
    float yaw_rate_rad_s = 0.15F;

    std::uint32_t command_duration_ms = 1000;
};

struct KeyboardTeleopEvent
{
    KeyboardTeleopAction action =
        KeyboardTeleopAction::INVALID;

    char key = '\0';

    LocomotionCommand command;

    bool stop_requested = false;
    bool quit_requested = false;

    std::string reason;
};

const char* keyboardTeleopActionToString(
    KeyboardTeleopAction action);

}  // namespace booster_t2
