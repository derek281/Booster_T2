#pragma once

#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

struct OdometryValidationLimits
{
    /*
     * Broad development sanity limits.
     *
     * These are NOT Booster T2 specifications.
     */

    double max_abs_position_m =
        100000.0;

    double max_abs_theta =
        100000.0;
};

class OdometryValidator
{
public:
    explicit OdometryValidator(
        const OdometryValidationLimits& limits =
            OdometryValidationLimits{});

    OdometryValidationResult validate(
        const OdometrySample& sample) const;

private:
    OdometryValidationLimits limits_;
};

}  // namespace booster_t2
