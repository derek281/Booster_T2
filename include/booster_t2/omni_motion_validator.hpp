#pragma once

#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

struct OmniMotionValidationLimits
{
    /*
     * Application development-test limits.
     * NOT Booster T2 hardware limits.
     */
    float max_abs_vx_mps = 1.50F;
    float max_abs_vy_mps = 0.50F;
    float max_abs_vyaw_rad_s = 1.00F;

    uint32_t max_duration_ms = 3000;
};

struct OmniMotionValidationResult
{
    bool finite = false;
    bool nonzero_command = false;

    bool vx_valid = false;
    bool vy_valid = false;
    bool vyaw_valid = false;

    bool duration_valid = false;

    bool overall_valid = false;

    std::string message;
};

class OmniMotionValidator
{
public:
    explicit OmniMotionValidator(
        const OmniMotionValidationLimits& limits =
            OmniMotionValidationLimits{});

    OmniMotionValidationResult validate(
        const OmniMotionRequest& request) const;

private:
    OmniMotionValidationLimits limits_;
};

}  // namespace booster_t2
