#include "booster_t2/health_monitor.hpp"

namespace booster_t2 {

const char* toString(HealthStatus status)
{
    switch (status)
    {
        case HealthStatus::UNKNOWN:
            return "UNKNOWN";

        case HealthStatus::OK:
            return "OK";

        case HealthStatus::STALE:
            return "STALE";

        case HealthStatus::DISCONNECTED:
            return "DISCONNECTED";
    }

    return "UNKNOWN";
}

HealthMonitor::HealthMonitor(
    const HealthThresholds& thresholds)
    : thresholds_(thresholds)
{
}

StreamHealth HealthMonitor::evaluateStream(
    bool valid,
    uint64_t timestamp_ns,
    uint64_t timeout_ns,
    uint64_t now_ns) const
{
    StreamHealth health;

    health.valid = valid;

    if (!valid || timestamp_ns == 0)
    {
        health.status = HealthStatus::UNKNOWN;
        health.age_ns = 0;

        return health;
    }

    if (now_ns >= timestamp_ns)
    {
        health.age_ns = now_ns - timestamp_ns;
    }
    else
    {
        health.age_ns = 0;
    }

    if (health.age_ns > timeout_ns)
    {
        health.status = HealthStatus::STALE;
    }
    else
    {
        health.status = HealthStatus::OK;
    }

    return health;
}

RobotHealth HealthMonitor::evaluate(
    const RobotState& state,
    uint64_t now_ns) const
{
    RobotHealth health;

    health.connected = state.connected;

    if (!state.connected)
    {
        health.overall = HealthStatus::DISCONNECTED;

        health.imu.status = HealthStatus::DISCONNECTED;
        health.battery.status = HealthStatus::DISCONNECTED;
        health.odometry.status = HealthStatus::DISCONNECTED;
        health.fall.status = HealthStatus::DISCONNECTED;
        health.remote_controller.status =
            HealthStatus::DISCONNECTED;
        health.joints.status = HealthStatus::DISCONNECTED;

        return health;
    }

    health.imu = evaluateStream(
        state.imu.valid,
        state.imu.timestamp_ns,
        thresholds_.imu_timeout_ns,
        now_ns);

    health.battery = evaluateStream(
        state.battery.valid,
        state.battery.timestamp_ns,
        thresholds_.battery_timeout_ns,
        now_ns);

    health.odometry = evaluateStream(
        state.odom.valid,
        state.odom.timestamp_ns,
        thresholds_.odom_timeout_ns,
        now_ns);

    health.fall = evaluateStream(
        state.fall.valid,
        state.fall.timestamp_ns,
        thresholds_.fall_timeout_ns,
        now_ns);

    health.remote_controller = evaluateStream(
        state.remote_controller.valid,
        state.remote_controller.timestamp_ns,
        thresholds_.remote_timeout_ns,
        now_ns);

    health.joints = evaluateStream(
        !state.joints.empty(),
        state.joints_timestamp_ns,
        thresholds_.joints_timeout_ns,
        now_ns);

    bool has_stale =
        health.imu.status == HealthStatus::STALE ||
        health.battery.status == HealthStatus::STALE ||
        health.odometry.status == HealthStatus::STALE ||
        health.fall.status == HealthStatus::STALE ||
        health.remote_controller.status == HealthStatus::STALE ||
        health.joints.status == HealthStatus::STALE;

    bool has_unknown =
        health.imu.status == HealthStatus::UNKNOWN ||
        health.battery.status == HealthStatus::UNKNOWN ||
        health.odometry.status == HealthStatus::UNKNOWN ||
        health.fall.status == HealthStatus::UNKNOWN ||
        health.remote_controller.status == HealthStatus::UNKNOWN ||
        health.joints.status == HealthStatus::UNKNOWN;

    if (has_stale)
    {
        health.overall = HealthStatus::STALE;
    }
    else if (has_unknown)
    {
        health.overall = HealthStatus::UNKNOWN;
    }
    else
    {
        health.overall = HealthStatus::OK;
    }

    return health;
}

}  // namespace booster_t2
