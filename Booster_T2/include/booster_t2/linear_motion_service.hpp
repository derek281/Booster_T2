#pragma once

#include "booster_t2/linear_motion.hpp"

namespace booster_t2 {

class LinearMotionService
{
public:
    LinearMotionResult executeMock(
        const LinearMotionRequest& request) const;
};

}  // namespace booster_t2
