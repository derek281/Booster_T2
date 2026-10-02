#pragma once

#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

class LateralMotionService
{
public:
    LateralMotionResult executeMock(
        const LateralMotionRequest& request) const;
};

}  // namespace booster_t2
