#pragma once

#include "booster_t2/gripper_control.hpp"

namespace booster_t2 {

class GripperController
{
public:
    virtual ~GripperController() = default;

    virtual GripperResult execute(
        const GripperRequest& request) = 0;
};

}  // namespace booster_t2
