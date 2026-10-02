#include "booster_t2/omni_motion_validator.hpp"

#include <cmath>

namespace booster_t2 {

OmniMotionValidator::
OmniMotionValidator(
    const OmniMotionValidationLimits& limits)
    : limits_(limits)
{
}

OmniMotionValidationResult
OmniMotionValidator::validate(
    const OmniMotionRequest& request) const
{
    OmniMotionValidationResult result;

    result.finite =
        std::isfinite(request.vx_mps) &&
        std::isfinite(request.vy_mps) &&
        std::isfinite(request.vyaw_rad_s);

    result.nonzero_command =
        request.vx_mps != 0.0F ||
        request.vy_mps != 0.0F ||
        request.vyaw_rad_s != 0.0F;

    result.vx_valid =
        std::fabs(request.vx_mps) <=
        limits_.max_abs_vx_mps;

    result.vy_valid =
        std::fabs(request.vy_mps) <=
        limits_.max_abs_vy_mps;

    result.vyaw_valid =
        std::fabs(request.vyaw_rad_s) <=
        limits_.max_abs_vyaw_rad_s;

    result.duration_valid =
        request.duration_ms > 0 &&
        request.duration_ms <=
            limits_.max_duration_ms;

    result.overall_valid =
        result.finite &&
        result.nonzero_command &&
        result.vx_valid &&
        result.vy_valid &&
        result.vyaw_valid &&
        result.duration_valid;

    result.message =
        result.overall_valid
            ? "Omnidirectional motion request valid"
            : "Omnidirectional motion request rejected";

    return result;
}

}  // namespace booster_t2
