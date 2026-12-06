#pragma once

#include "booster_t2/arm_state.hpp"

namespace booster_t2 {

class ArmStateSource
{
public:
    virtual ~ArmStateSource() = default;

    virtual bool read(
        ArmState& state) = 0;
};

}  // namespace booster_t2
