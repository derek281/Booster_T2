#include "booster_t2/low_level_state_monitor.hpp"

namespace booster_t2 {

LowLevelStateMonitor::LowLevelStateMonitor(
    uint64_t stale_threshold_ns)
    : stale_threshold_ns_(
          stale_threshold_ns)
{
}

LowLevelStateStatus
LowLevelStateMonitor::evaluate(
    const LowLevelStateSnapshot& state,
    uint64_t now_ns) const
{
    LowLevelStateStatus status;

    status.now_ns = now_ns;

    status.state_timestamp_ns =
        state.timestamp_ns;

    status.stale_threshold_ns =
        stale_threshold_ns_;

    status.connected =
        state.connected;

    status.valid =
        state.valid;

    if (!state.connected)
    {
        status.health =
            LowLevelStateHealth::DISCONNECTED;

        return status;
    }

    if (!state.valid)
    {
        status.health =
            LowLevelStateHealth::UNKNOWN;

        return status;
    }

    if (now_ns < state.timestamp_ns)
    {
        status.health =
            LowLevelStateHealth::ERROR;

        return status;
    }

    status.age_ns =
        now_ns -
        state.timestamp_ns;

    if (
        status.age_ns >
        stale_threshold_ns_)
    {
        status.health =
            LowLevelStateHealth::STALE;

        return status;
    }

    status.health =
        LowLevelStateHealth::OK;

    return status;
}

}  // namespace booster_t2
