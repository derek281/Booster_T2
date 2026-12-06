#include "booster_t2/gamepad_axis.hpp"

#include <algorithm>
#include <cmath>

namespace booster_t2 {

float
GamepadAxis::normalize(
    std::int16_t raw)
{
    if (raw >= 0)
    {
        return
            std::min(
                1.0F,
                static_cast<float>(raw) /
                    32767.0F);
    }

    return
        std::max(
            -1.0F,
            static_cast<float>(raw) /
                32768.0F);
}

float
GamepadAxis::applyDeadzone(
    float value,
    float deadzone)
{
    deadzone =
        std::clamp(
            deadzone,
            0.0F,
            0.99F);

    const float magnitude =
        std::fabs(value);

    if (magnitude <= deadzone)
    {
        return 0.0F;
    }

    const float scaled =
        (magnitude - deadzone) /
        (1.0F - deadzone);

    return
        std::copysign(
            std::min(
                1.0F,
                scaled),
            value);
}

}  // namespace booster_t2
