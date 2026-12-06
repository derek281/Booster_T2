#pragma once

#include <cstdint>

namespace booster_t2 {

class GamepadAxis
{
public:
    static float normalize(
        std::int16_t raw);

    static float applyDeadzone(
        float value,
        float deadzone);
};

}  // namespace booster_t2
