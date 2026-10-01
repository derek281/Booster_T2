#pragma once

#include <cstdint>

#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

class OdometryMonitor
{
public:
    explicit OdometryMonitor(
        uint64_t stale_threshold_ns =
            1000000000ULL);

    OdometryStatus evaluate(
        const OdometrySample& sample,
        uint64_t now_ns) const;

private:
    uint64_t stale_threshold_ns_;
};

}  // namespace booster_t2
