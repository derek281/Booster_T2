#pragma once

#include <cstdint>

#include "booster_t2/remote_controller_state.hpp"

namespace booster_t2 {

class RemoteControllerMonitor
{
public:
    explicit RemoteControllerMonitor(
        uint64_t stale_threshold_ns =
            1000000000ULL);

    RemoteControllerStatus evaluate(
        const RemoteControllerSample& sample,
        uint64_t now_ns) const;

private:
    uint64_t stale_threshold_ns_;
};

}  // namespace booster_t2
