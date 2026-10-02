#include "booster_t2/head_control_validator.hpp"

#include <cmath>

namespace booster_t2 {

HeadControlValidator::HeadControlValidator(
    const HeadControlValidationLimits& limits)
    : limits_(limits)
{
}

HeadControlValidationResult
HeadControlValidator::validate(
    const HeadCommandRequest& request) const
{
    HeadControlValidationResult result;

    result.type_valid =
        request.type ==
            HeadCommandType::POSITION ||
        request.type ==
            HeadCommandType::POSITION_WITH_TIME ||
        request.type ==
            HeadCommandType::DIRECTION;

    result.finite =
        std::isfinite(request.pitch_rad) &&
        std::isfinite(request.yaw_rad);

    result.angle_valid =
        std::fabs(request.pitch_rad) <=
            limits_.max_abs_pitch_rad &&
        std::fabs(request.yaw_rad) <=
            limits_.max_abs_yaw_rad;

    result.time_valid = true;
    result.direction_valid = true;

    if (
        request.type ==
        HeadCommandType::POSITION_WITH_TIME)
    {
        result.time_valid =
            request.time_millis > 0 &&
            request.time_millis <=
                limits_.max_time_millis;
    }

    if (
        request.type ==
        HeadCommandType::DIRECTION)
    {
        result.direction_valid =
            request.pitch_direction >= -1 &&
            request.pitch_direction <= 1 &&
            request.yaw_direction >= -1 &&
            request.yaw_direction <= 1;

        /*
         * Direction mode does not use target angles.
         */
        result.angle_valid = true;
    }

    result.overall_valid =
        result.type_valid &&
        result.finite &&
        result.angle_valid &&
        result.time_valid &&
        result.direction_valid;

    result.message =
        result.overall_valid
            ? "Head command valid"
            : "Head command rejected";

    return result;
}

}  // namespace booster_t2
