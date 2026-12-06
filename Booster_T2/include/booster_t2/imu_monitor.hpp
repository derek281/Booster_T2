#pragma once

#include <cstdint>

#include "booster_t2/imu_state.hpp"

namespace booster_t2 {

class ImuMonitor
{
public:
    explicit ImuMonitor(
        uint64_t stale_threshold_ns =
            1000000000ULL);

    ImuStatus evaluate(
        const ImuSample& sample,
        uint64_t now_ns) const;

private:
    uint64_t stale_threshold_ns_;
};

}  // namespace booster_t2
