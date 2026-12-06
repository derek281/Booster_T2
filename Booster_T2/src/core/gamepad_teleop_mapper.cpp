#include "booster_t2/gamepad_teleop_mapper.hpp"

#include <cmath>

#include "booster_t2/gamepad_axis.hpp"

namespace booster_t2 {

GamepadTeleopMapper::GamepadTeleopMapper(
    GamepadTeleopConfig config)
    : config_(config)
{
}

const GamepadTeleopConfig&
GamepadTeleopMapper::config() const
{
    return config_;
}

GamepadTeleopDecision
GamepadTeleopMapper::map(
    const GamepadState& state) const
{
    GamepadTeleopDecision result;

    result.command.duration_ms =
        config_.command_duration_ms;

    if (!state.connected)
    {
        result.status =
            GamepadTeleopStatus::DISCONNECTED;

        result.stop_required = true;

        result.reason =
            "Gamepad disconnected";

        return result;
    }

    if (!state.read_ok)
    {
        result.status =
            GamepadTeleopStatus::READ_ERROR;

        result.stop_required = true;

        result.reason =
            "Gamepad read error";

        return result;
    }

    if (!state.deadman_pressed)
    {
        result.status =
            GamepadTeleopStatus::STOP_REQUEST;

        result.stop_required = true;

        result.reason =
            "Deadman released";

        return result;
    }

    const float vx_axis =
        GamepadAxis::applyDeadzone(
            state.axis_vx,
            config_.deadzone);

    const float vy_axis =
        GamepadAxis::applyDeadzone(
            state.axis_vy,
            config_.deadzone);

    const float vyaw_axis =
        GamepadAxis::applyDeadzone(
            state.axis_vyaw,
            config_.deadzone);

    /*
     * Typical gamepads report stick-up as negative Y.
     * Application mapping therefore uses -axis_vx.
     *
     * Horizontal mappings preserve sign:
     * +left-stick-x  -> +vy
     * +right-stick-x -> +vyaw
     *
     * Exact physical direction remains configurable/validatable.
     */
    result.command.vx_mps =
        -vx_axis *
        config_.forward_speed_mps;

    result.command.vy_mps =
        vy_axis *
        config_.lateral_speed_mps;

    result.command.vyaw_rad_s =
        vyaw_axis *
        config_.yaw_rate_rad_s;

    const bool neutral =
        std::fabs(result.command.vx_mps) <
            0.0001F &&
        std::fabs(result.command.vy_mps) <
            0.0001F &&
        std::fabs(result.command.vyaw_rad_s) <
            0.0001F;

    if (neutral)
    {
        result.status =
            GamepadTeleopStatus::STOP_REQUEST;

        result.stop_required = true;

        result.reason =
            "Gamepad sticks neutral";

        return result;
    }

    result.status =
        GamepadTeleopStatus::MOTION_REQUEST;

    result.reason =
        "Gamepad motion request";

    return result;
}

}  // namespace booster_t2
