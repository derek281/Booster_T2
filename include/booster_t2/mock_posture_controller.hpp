#pragma once

#include "booster_t2/posture_control.hpp"

namespace booster_t2 {

class MockPostureController
{
public:
    PostureCommandResult execute(
        const PostureCommandRequest& request) const;
};

}  // namespace booster_t2
