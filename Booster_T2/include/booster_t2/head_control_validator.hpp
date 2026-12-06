#pragma once

#include "booster_t2/head_control.hpp"

namespace booster_t2 {

struct HeadControlValidationLimits
{
    /*
     * APPLICATION DEVELOPMENT TEST LIMITS ONLY.
     *
     * These are intentionally small and are NOT claimed
     * to be Booster T2 mechanical or firmware limits.
     */
    float max_abs_pitch_rad = 0.30F;
    float max_abs_yaw_rad = 0.30F;

    int max_time_millis = 3000;
};

struct HeadControlValidationResult
{
    bool type_valid = false;
    bool finite = false;
    bool angle_valid = false;
    bool time_valid = false;
    bool direction_valid = false;

    bool overall_valid = false;

    std::string message;
};

class HeadControlValidator
{
public:
    explicit HeadControlValidator(
        const HeadControlValidationLimits& limits =
            HeadControlValidationLimits{});

    HeadControlValidationResult validate(
        const HeadCommandRequest& request) const;

private:
    HeadControlValidationLimits limits_;
};

}  // namespace booster_t2
