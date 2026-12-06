#include "booster_t2/remote_controller_monitor.hpp"

namespace booster_t2 {

RemoteControllerMonitor::
RemoteControllerMonitor(
    uint64_t stale_threshold_ns)
    : stale_threshold_ns_(
          stale_threshold_ns)
{
}

RemoteControllerStatus
RemoteControllerMonitor::evaluate(
    const RemoteControllerSample& sample,
    uint64_t now_ns) const
{
    RemoteControllerStatus status;

    status.now_ns = now_ns;
    status.timestamp_ns = sample.timestamp_ns;
    status.stale_threshold_ns =
        stale_threshold_ns_;

    status.connected =
        sample.connected;

    status.valid =
        sample.valid;

    if (!sample.connected)
    {
        status.health =
            RemoteControllerHealth::DISCONNECTED;
        return status;
    }

    if (!sample.valid)
    {
        status.health =
            RemoteControllerHealth::INVALID;
        return status;
    }

    if (now_ns < sample.timestamp_ns)
    {
        status.health =
            RemoteControllerHealth::ERROR;
        return status;
    }

    status.age_ns =
        now_ns - sample.timestamp_ns;

    if (status.age_ns > stale_threshold_ns_)
    {
        status.health =
            RemoteControllerHealth::STALE;
        return status;
    }

    status.health =
        RemoteControllerHealth::OK;

    return status;
}

}  // namespace booster_t2
