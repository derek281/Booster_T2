#include "booster_t2/turning_motion_validator.hpp"

#include <cmath>

namespace booster_t2 {

TurningMotionValidator::
TurningMotionValidator(
    const TurningMotionValidationLimits& limits)
    : limits_(limits)
{
}

TurningMotionValidationResult
TurningMotionValidator::validate(
    const TurningMotionRequest& request) const
{
    TurningMotionValidationResult result;

    result.direction_valid =
        request.direction ==
            TurningDirection::LEFT ||
        request.direction ==
            TurningDirection::RIGHT ||
        request.direction ==
            TurningDirection::STOP;

    if (
        request.direction ==
        TurningDirection::STOP)
    {
        result.yaw_rate_valid =
            request.yaw_rate_rad_s == 0.0F;

        result.duration_valid = true;
    }
    else
    {
        result.yaw_rate_valid =
            std::isfinite(
                request.yaw_rate_rad_s) &&
            request.yaw_rate_rad_s > 0.0F &&
            request.yaw_rate_rad_s <=
                limits_.max_test_yaw_rate_rad_s;

        result.duration_valid =
            request.duration_ms > 0 &&
            request.duration_ms <=
                limits_.max_test_duration_ms;
    }

    result.overall_valid =
        result.direction_valid &&
        result.yaw_rate_valid &&
        result.duration_valid;

    result.message =
        result.overall_valid
            ? "Turning motion request valid"
            : "Turning motion request rejected";

    return result;
}

}  // namespace booster_t2
