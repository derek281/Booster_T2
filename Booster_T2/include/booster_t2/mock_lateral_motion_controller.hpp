#pragma once

#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

class MockLateralMotionController
{
public:
    LateralMotionResult execute(
        const LateralMotionRequest& request) const;
};

}  // namespace booster_t2
