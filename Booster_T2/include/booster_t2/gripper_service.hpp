#pragma once

#include "booster_t2/gripper_controller.hpp"

namespace booster_t2 {

class GripperService
{
public:
    GripperResult execute(
        GripperController& controller,
        const GripperRequest& request) const;
};

}  // namespace booster_t2
