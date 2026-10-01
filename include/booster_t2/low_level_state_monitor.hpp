#pragma once

#include <cstdint>

#include "booster_t2/low_level_state.hpp"

namespace booster_t2 {

class LowLevelStateMonitor
{
public:
    explicit LowLevelStateMonitor(
        uint64_t stale_threshold_ns =
            1000000000ULL);

    LowLevelStateStatus evaluate(
        const LowLevelStateSnapshot& state,
        uint64_t now_ns) const;

private:
    uint64_t stale_threshold_ns_;
};

}  // namespace booster_t2
