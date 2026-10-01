#include "booster_t2/diagnostics.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

DiagnosticsSnapshot DiagnosticsBuilder::build(
    const RobotState& state,
    const RobotHealth& health,
    uint64_t now_ns) const
{
    DiagnosticsSnapshot snapshot;

    snapshot.timestamp_ns = now_ns;

    snapshot.connected = state.connected;

    snapshot.mode = state.mode;
    snapshot.robot_status = state.status;

    snapshot.overall_health =
        toString(health.overall);

    snapshot.imu_health =
        toString(health.imu.status);

    snapshot.battery_health =
        toString(health.battery.status);

    snapshot.odometry_health =
        toString(health.odometry.status);

    snapshot.fall_health =
        toString(health.fall.status);

    snapshot.remote_health =
        toString(health.remote_controller.status);

    snapshot.joints_health =
        toString(health.joints.status);

    snapshot.joint_count =
        state.joints.size();

    snapshot.battery_percentage =
        state.battery.percentage;

    snapshot.fallen =
        state.fall.fallen;

    return snapshot;
}

std::string DiagnosticsBuilder::toText(
    const DiagnosticsSnapshot& s) const
{
    std::ostringstream out;

    out
        << "timestamp_ns=" << s.timestamp_ns << "\n"
        << "connected=" << (s.connected ? "true" : "false") << "\n"
        << "mode=" << s.mode << "\n"
        << "robot_status=" << s.robot_status << "\n"
        << "overall_health=" << s.overall_health << "\n"
        << "imu_health=" << s.imu_health << "\n"
        << "battery_health=" << s.battery_health << "\n"
        << "odometry_health=" << s.odometry_health << "\n"
        << "fall_health=" << s.fall_health << "\n"
        << "remote_health=" << s.remote_health << "\n"
        << "joints_health=" << s.joints_health << "\n"
        << "joint_count=" << s.joint_count << "\n"
        << "battery_percentage="
        << std::fixed << std::setprecision(1)
        << s.battery_percentage << "\n"
        << "fallen=" << (s.fallen ? "true" : "false") << "\n";

    return out.str();
}

std::string DiagnosticsBuilder::toJson(
    const DiagnosticsSnapshot& s) const
{
    std::ostringstream out;

    out
        << "{"
        << "\"timestamp_ns\":" << s.timestamp_ns << ","
        << "\"connected\":" << (s.connected ? "true" : "false") << ","
        << "\"mode\":\"" << s.mode << "\","
        << "\"robot_status\":\"" << s.robot_status << "\","
        << "\"overall_health\":\"" << s.overall_health << "\","
        << "\"imu_health\":\"" << s.imu_health << "\","
        << "\"battery_health\":\"" << s.battery_health << "\","
        << "\"odometry_health\":\"" << s.odometry_health << "\","
        << "\"fall_health\":\"" << s.fall_health << "\","
        << "\"remote_health\":\"" << s.remote_health << "\","
        << "\"joints_health\":\"" << s.joints_health << "\","
        << "\"joint_count\":" << s.joint_count << ","
        << "\"battery_percentage\":"
        << std::fixed << std::setprecision(1)
        << s.battery_percentage << ","
        << "\"fallen\":" << (s.fallen ? "true" : "false")
        << "}";

    return out.str();
}

}  // namespace booster_t2
