#pragma once

#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

class LateralMotionGate
{
public:
    bool authorized(
        const LateralMotionRequest& request) const;
};

}  // namespace booster_t2
