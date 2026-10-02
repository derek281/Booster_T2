#pragma once

#include "booster_t2/arm_state.hpp"
#include "booster_t2/arm_state_source.hpp"

namespace booster_t2 {

class ArmStateService
{
public:
    bool read(
        ArmStateSource& source,
        ArmState& state) const;
};

}  // namespace booster_t2
