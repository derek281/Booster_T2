#pragma once

#include "booster_t2/low_level_state.hpp"

namespace booster_t2 {

class LowLevelStateSource
{
public:
    virtual ~LowLevelStateSource() = default;

    virtual LowLevelStateSnapshot read() = 0;

    virtual const char* backendName() const = 0;
};

}  // namespace booster_t2
