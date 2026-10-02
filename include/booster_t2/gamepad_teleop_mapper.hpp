#pragma once

#include "booster_t2/gamepad_teleop.hpp"

namespace booster_t2 {

class GamepadTeleopMapper
{
public:
    explicit GamepadTeleopMapper(
        GamepadTeleopConfig config = {});

    GamepadTeleopDecision map(
        const GamepadState& state) const;

    const GamepadTeleopConfig& config() const;

private:
    GamepadTeleopConfig config_;
};

}  // namespace booster_t2
