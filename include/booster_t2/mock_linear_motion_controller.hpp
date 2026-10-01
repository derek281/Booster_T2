#pragma once

#include "booster_t2/linear_motion.hpp"

namespace booster_t2 {

class MockLinearMotionController
{
public:
    LinearMotionResult execute(
        const LinearMotionRequest& request) const;
};

}  // namespace booster_t2
