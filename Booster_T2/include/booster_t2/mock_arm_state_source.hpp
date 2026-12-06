#pragma once

#include "booster_t2/arm_state_source.hpp"

namespace booster_t2 {

class MockArmStateSource :
    public ArmStateSource
{
public:
    bool read(
        ArmState& state) override;
};

}  // namespace booster_t2
