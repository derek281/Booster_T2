#pragma once

#include <cstdint>
#include <string>

#include "booster_t2/locomotion_supervisor.hpp"

namespace booster_t2 {

enum class GamepadTeleopStatus
{
    IDLE = 0,
    MOTION_REQUEST,
    STOP_REQUEST,
    INVALID_INPUT,
    DISCONNECTED,
    READ_ERROR,
    BLOCKED_SUPERVISOR
};

struct GamepadMapping
{
    std::uint8_t axis_vx = 1;
    std::uint8_t axis_vy = 0;
    std::uint8_t axis_vyaw = 3;

    std::uint8_t deadman_button = 4;
};

struct GamepadTeleopConfig
{
    float forward_speed_mps = 0.08F;
    float lateral_speed_mps = 0.06F;
    float yaw_rate_rad_s = 0.15F;

    float deadzone = 0.15F;

    std::uint32_t command_duration_ms = 1000;

    GamepadMapping mapping;
};

struct GamepadState
{
    bool connected = true;
    bool read_ok = true;

    float axis_vx = 0.0F;
    float axis_vy = 0.0F;
    float axis_vyaw = 0.0F;

    bool deadman_pressed = false;
};

struct GamepadTeleopDecision
{
    GamepadTeleopStatus status =
        GamepadTeleopStatus::IDLE;

    LocomotionCommand command;

    bool supervisor_evaluated = false;
    bool motion_authorized = false;
    bool stop_required = false;

    LocomotionSupervisorDecision supervisor_decision;

    std::string reason;
};

const char* gamepadTeleopStatusToString(
    GamepadTeleopStatus status);

}  // namespace booster_t2
