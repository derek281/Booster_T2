#pragma once

#include "booster_t2/turning_motion.hpp"

namespace booster_t2 {

class MockTurningMotionController
{
public:
    TurningMotionResult execute(
        const TurningMotionRequest& request) const;
};

}  // namespace booster_t2
