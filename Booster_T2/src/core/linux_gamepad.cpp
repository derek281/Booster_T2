#include "booster_t2/linux_gamepad.hpp"

#include "booster_t2/gamepad_axis.hpp"

namespace booster_t2 {

LinuxGamepadState::LinuxGamepadState(
    std::size_t axis_count,
    std::size_t button_count)
    : axes_(axis_count, 0),
      buttons_(button_count, false)
{
}

bool
LinuxGamepadState::applyAxis(
    std::uint8_t number,
    std::int16_t raw_value)
{
    if (number >= axes_.size())
    {
        return false;
    }

    axes_[number] =
        raw_value;

    return true;
}

bool
LinuxGamepadState::applyButton(
    std::uint8_t number,
    std::int16_t raw_value)
{
    if (number >= buttons_.size())
    {
        return false;
    }

    buttons_[number] =
        raw_value != 0;

    return true;
}

GamepadState
LinuxGamepadState::toTeleopState(
    const GamepadMapping& mapping) const
{
    GamepadState state;

    state.connected =
        connected_;

    state.read_ok =
        read_ok_;

    if (
        mapping.axis_vx >= axes_.size() ||
        mapping.axis_vy >= axes_.size() ||
        mapping.axis_vyaw >= axes_.size() ||
        mapping.deadman_button >=
            buttons_.size())
    {
        state.read_ok = false;
        return state;
    }

    state.axis_vx =
        GamepadAxis::normalize(
            axes_[mapping.axis_vx]);

    state.axis_vy =
        GamepadAxis::normalize(
            axes_[mapping.axis_vy]);

    state.axis_vyaw =
        GamepadAxis::normalize(
            axes_[mapping.axis_vyaw]);

    state.deadman_pressed =
        buttons_[
            mapping.deadman_button];

    return state;
}

void
LinuxGamepadState::setConnected(
    bool connected)
{
    connected_ = connected;
}

void
LinuxGamepadState::setReadOk(
    bool read_ok)
{
    read_ok_ = read_ok;
}

}  // namespace booster_t2
