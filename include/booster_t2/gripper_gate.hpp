#pragma once

#include "booster_t2/gripper_control.hpp"

namespace booster_t2 {

class GripperGate
{
public:
    GripperStatus evaluate(
        const GripperRequest& request) const;
};

}  // namespace booster_t2
