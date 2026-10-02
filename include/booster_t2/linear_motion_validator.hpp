#pragma once

#include "booster_t2/linear_motion.hpp"

namespace booster_t2 {

struct LinearMotionValidationLimits
{
    /*
     * Development-test limits for this application.
     * These are NOT Booster T2 hardware limits.
     */
    float max_test_speed_mps = 1.50F;

    uint32_t max_test_duration_ms = 3000;
};

struct LinearMotionValidationResult
{
    bool direction_valid = false;
    bool speed_valid = false;
    bool duration_valid = false;

    bool overall_valid = false;

    std::string message;
};

class LinearMotionValidator
{
public:
    explicit LinearMotionValidator(
        const LinearMotionValidationLimits& limits =
            LinearMotionValidationLimits{});

    LinearMotionValidationResult validate(
        const LinearMotionRequest& request) const;

private:
    LinearMotionValidationLimits limits_;
};

}  // namespace booster_t2
