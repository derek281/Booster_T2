#pragma once

#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

class OmniMotionService
{
public:
    OmniMotionResult executeMock(
        const OmniMotionRequest& request) const;
};

}  // namespace booster_t2
