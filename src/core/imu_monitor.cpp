#include "booster_t2/imu_monitor.hpp"

namespace booster_t2 {

ImuMonitor::ImuMonitor(
    uint64_t stale_threshold_ns)
    : stale_threshold_ns_(
          stale_threshold_ns)
{
}

ImuStatus ImuMonitor::evaluate(
    const ImuSample& sample,
    uint64_t now_ns) const
{
    ImuStatus status;

    status.now_ns = now_ns;

    status.timestamp_ns =
        sample.timestamp_ns;

    status.stale_threshold_ns =
        stale_threshold_ns_;

    status.connected =
        sample.connected;

    status.valid =
        sample.valid;

    if (!sample.connected)
    {
        status.health =
            ImuHealth::DISCONNECTED;

        return status;
    }

    if (!sample.valid)
    {
        status.health =
            ImuHealth::INVALID;

        return status;
    }

    if (now_ns < sample.timestamp_ns)
    {
        status.health =
            ImuHealth::ERROR;

        return status;
    }

    status.age_ns =
        now_ns -
        sample.timestamp_ns;

    if (
        status.age_ns >
        stale_threshold_ns_)
    {
        status.health =
            ImuHealth::STALE;

        return status;
    }

    status.health =
        ImuHealth::OK;

    return status;
}

}  // namespace booster_t2
