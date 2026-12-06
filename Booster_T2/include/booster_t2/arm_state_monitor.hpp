#pragma once

#include <cstdint>

#include "booster_t2/arm_state.hpp"

namespace booster_t2 {

struct ArmStateMonitorConfig
{
    uint64_t stale_after_ns =
        1000000000ULL;
};

class ArmStateMonitor
{
public:
    explicit ArmStateMonitor(
        const ArmStateMonitorConfig& config =
            ArmStateMonitorConfig{});

    ArmStateHealth evaluate(
        bool connected,
        bool valid,
        uint64_t age_ns) const;

private:
    ArmStateMonitorConfig config_;
};

}  // namespace booster_t2
