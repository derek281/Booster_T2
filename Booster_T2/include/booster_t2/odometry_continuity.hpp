#pragma once

#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

struct OdometryContinuityLimits
{
    /*
     * Development-only jump limits.
     *
     * These should be tuned after measuring the real
     * odometry rate and expected robot motion.
     */

    double max_position_jump_m =
        5.0;

    double max_theta_jump =
        3.5;
};

class OdometryContinuityChecker
{
public:
    explicit OdometryContinuityChecker(
        const OdometryContinuityLimits& limits =
            OdometryContinuityLimits{});

    OdometryDelta compare(
        const OdometrySample& previous,
        const OdometrySample& current) const;

private:
    OdometryContinuityLimits limits_;
};

}  // namespace booster_t2
