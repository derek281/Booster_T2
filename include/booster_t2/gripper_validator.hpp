#pragma once

#include "booster_t2/gripper_control.hpp"

namespace booster_t2 {

class GripperValidator
{
public:
    bool valid(
        const GripperCommand& command) const;
};

}  // namespace booster_t2
