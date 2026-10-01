#pragma once

#include "booster_t2/imu_state.hpp"

namespace booster_t2 {

struct ImuValidationLimits
{
    /*
     * Development-time broad limits only.
     *
     * These are not Booster hardware specifications.
     * Tune them later using physical measurements.
     */

    double max_abs_rpy = 20.0;

    double max_gyro_norm = 100.0;

    double max_acceleration_norm = 100.0;
};

class ImuValidator
{
public:
    explicit ImuValidator(
        const ImuValidationLimits& limits =
            ImuValidationLimits{});

    ImuValidationResult validate(
        const ImuSample& sample) const;

private:
    ImuValidationLimits limits_;
};

}  // namespace booster_t2
