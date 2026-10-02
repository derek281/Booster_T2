#pragma once

#include "booster_t2/gripper_controller.hpp"

namespace booster_t2 {

class MockGripperController :
    public GripperController
{
public:
    GripperResult execute(
        const GripperRequest& request) override;
};

}  // namespace booster_t2
