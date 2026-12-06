#pragma once

#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

class OmniMotionGate
{
public:
    bool authorized(
        const OmniMotionRequest& request) const;
};

}  // namespace booster_t2
