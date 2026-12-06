#include "booster_t2/linear_motion_validator.hpp"

#include <cmath>

namespace booster_t2 {

LinearMotionValidator::LinearMotionValidator(
    const LinearMotionValidationLimits& limits)
    : limits_(limits)
{
}

LinearMotionValidationResult
LinearMotionValidator::validate(
    const LinearMotionRequest& request) const
{
    LinearMotionValidationResult result;

    result.direction_valid =
        request.direction ==
            LinearMotionDirection::FORWARD ||
        request.direction ==
            LinearMotionDirection::BACKWARD ||
        request.direction ==
            LinearMotionDirection::STOP;

    if (
        request.direction ==
        LinearMotionDirection::STOP)
    {
        result.speed_valid =
            request.speed_mps == 0.0F;

        result.duration_valid = true;
    }
    else
    {
        result.speed_valid =
            std::isfinite(request.speed_mps) &&
            request.speed_mps > 0.0F &&
            request.speed_mps <=
                limits_.max_test_speed_mps;

        result.duration_valid =
            request.duration_ms > 0 &&
            request.duration_ms <=
                limits_.max_test_duration_ms;
    }

    result.overall_valid =
        result.direction_valid &&
        result.speed_valid &&
        result.duration_valid;

    result.message =
        result.overall_valid
            ? "Linear motion request valid"
            : "Linear motion request rejected";

    return result;
}

}  // namespace booster_t2
