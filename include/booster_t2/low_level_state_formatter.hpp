#pragma once

#include <string>

#include "booster_t2/low_level_state.hpp"

namespace booster_t2 {

class LowLevelStateFormatter
{
public:
    std::string toText(
        const LowLevelStateSnapshot& state,
        const LowLevelStateStatus& status) const;

    std::string toJson(
        const LowLevelStateSnapshot& state,
        const LowLevelStateStatus& status) const;
};

}  // namespace booster_t2
