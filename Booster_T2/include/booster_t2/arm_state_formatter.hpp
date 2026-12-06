#pragma once

#include <string>

#include "booster_t2/arm_state.hpp"

namespace booster_t2 {

class ArmStateFormatter
{
public:
    std::string toText(
        const ArmState& state) const;

    std::string toJson(
        const ArmState& state) const;
};

}  // namespace booster_t2
