#pragma once

#include <cstdint>
#include <vector>

#include "booster_t2/gamepad_teleop.hpp"

namespace booster_t2 {

class LinuxGamepadState
{
public:
    LinuxGamepadState(
        std::size_t axis_count,
        std::size_t button_count);

    bool applyAxis(
        std::uint8_t number,
        std::int16_t raw_value);

    bool applyButton(
        std::uint8_t number,
        std::int16_t raw_value);

    GamepadState toTeleopState(
        const GamepadMapping& mapping) const;

    void setConnected(bool connected);
    void setReadOk(bool read_ok);

private:
    std::vector<std::int16_t> axes_;
    std::vector<bool> buttons_;

    bool connected_ = true;
    bool read_ok_ = true;
};

}  // namespace booster_t2
