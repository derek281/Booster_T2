#pragma once

#include "booster_t2/turning_motion.hpp"

namespace booster_t2 {

struct TurningMotionValidationLimits
{
    /*
     * Development-test values only.
     * NOT Booster T2 physical limits.
     */
    float max_test_yaw_rate_rad_s = 0.50F;

    uint32_t max_test_duration_ms = 3000;
};

struct TurningMotionValidationResult
{
    bool direction_valid = false;
    bool yaw_rate_valid = false;
    bool duration_valid = false;

    bool overall_valid = false;

    std::string message;
};

class TurningMotionValidator
{
public:
    explicit TurningMotionValidator(
        const TurningMotionValidationLimits& limits =
            TurningMotionValidationLimits{});

    TurningMotionValidationResult validate(
        const TurningMotionRequest& request) const;

private:
    TurningMotionValidationLimits limits_;
};

}  // namespace booster_t2
