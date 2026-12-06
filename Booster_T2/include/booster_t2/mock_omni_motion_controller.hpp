#pragma once

#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

class MockOmniMotionController
{
public:
    OmniMotionResult execute(
        const OmniMotionRequest& request) const;
};

}  // namespace booster_t2
