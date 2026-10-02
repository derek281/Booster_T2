#pragma once

#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

struct LateralMotionValidationLimits
{
    /*
     * Application development-test limits.
     * NOT Booster T2 hardware limits.
     */
    float max_test_speed_mps = 0.25F;

    uint32_t max_test_duration_ms = 3000;
};

struct LateralMotionValidationResult
{
    bool direction_valid = false;
    bool speed_valid = false;
    bool duration_valid = false;

    bool overall_valid = false;

    std::string message;
};

class LateralMotionValidator
{
public:
    explicit LateralMotionValidator(
        const LateralMotionValidationLimits& limits =
            LateralMotionValidationLimits{});

    LateralMotionValidationResult validate(
        const LateralMotionRequest& request) const;

private:
    LateralMotionValidationLimits limits_;
};

}  // namespace booster_t2
