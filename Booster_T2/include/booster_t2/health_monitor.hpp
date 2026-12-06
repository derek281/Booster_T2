#pragma once

#include "booster_t2/state_health.hpp"

namespace booster_t2 {

class HealthMonitor
{
public:
    explicit HealthMonitor(
        const HealthThresholds& thresholds = HealthThresholds{});

    RobotHealth evaluate(
        const RobotState& state,
        uint64_t now_ns) const;

private:
    StreamHealth evaluateStream(
        bool valid,
        uint64_t timestamp_ns,
        uint64_t timeout_ns,
        uint64_t now_ns) const;

    HealthThresholds thresholds_;
};

}  // namespace booster_t2
