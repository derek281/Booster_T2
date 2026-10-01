#include "booster_t2/odometry_monitor.hpp"

namespace booster_t2 {

OdometryMonitor::OdometryMonitor(
    uint64_t stale_threshold_ns)
    : stale_threshold_ns_(
          stale_threshold_ns)
{
}

OdometryStatus OdometryMonitor::evaluate(
    const OdometrySample& sample,
    uint64_t now_ns) const
{
    OdometryStatus status;

    status.now_ns =
        now_ns;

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
            OdometryHealth::DISCONNECTED;

        return status;
    }

    if (!sample.valid)
    {
        status.health =
            OdometryHealth::INVALID;

        return status;
    }

    if (
        now_ns <
        sample.timestamp_ns)
    {
        status.health =
            OdometryHealth::ERROR;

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
            OdometryHealth::STALE;

        return status;
    }

    status.health =
        OdometryHealth::OK;

    return status;
}

}  // namespace booster_t2
