#include "booster_t2/odometry_validator.hpp"

#include <cmath>

namespace booster_t2 {

OdometryValidator::OdometryValidator(
    const OdometryValidationLimits& limits)
    : limits_(limits)
{
}

OdometryValidationResult
OdometryValidator::validate(
    const OdometrySample& sample) const
{
    OdometryValidationResult result;

    result.finite =
        std::isfinite(sample.x) &&
        std::isfinite(sample.y) &&
        std::isfinite(sample.theta);

    if (!result.finite)
    {
        result.message =
            "Odometry contains non-finite values";

        return result;
    }

    result.position_plausible =
        std::abs(sample.x) <=
            limits_.max_abs_position_m &&
        std::abs(sample.y) <=
            limits_.max_abs_position_m;

    result.theta_plausible =
        std::abs(sample.theta) <=
        limits_.max_abs_theta;

    result.overall_valid =
        sample.valid &&
        result.position_plausible &&
        result.theta_plausible;

    if (result.overall_valid)
    {
        result.message =
            "Odometry passes development plausibility checks";
    }
    else
    {
        result.message =
            "Odometry failed development plausibility checks";
    }

    return result;
}

}  // namespace booster_t2
