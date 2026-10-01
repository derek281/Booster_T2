#pragma once

#include "booster_t2/low_level_state_source.hpp"

namespace booster_t2 {

class MockLowLevelStateSource :
    public LowLevelStateSource
{
public:
    LowLevelStateSnapshot read() override;

    const char* backendName() const override;
};

}  // namespace booster_t2
