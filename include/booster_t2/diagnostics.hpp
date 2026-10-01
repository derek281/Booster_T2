#pragma once

#include <cstdint>
#include <string>

#include "booster_t2/robot_state.hpp"
#include "booster_t2/state_health.hpp"

namespace booster_t2 {

struct DiagnosticsSnapshot
{
    uint64_t timestamp_ns = 0;

    bool connected = false;

    std::string mode;
    std::string robot_status;

    std::string overall_health;

    std::string imu_health;
    std::string battery_health;
    std::string odometry_health;
    std::string fall_health;
    std::string remote_health;
    std::string joints_health;

    std::size_t joint_count = 0;

    double battery_percentage = 0.0;

    bool fallen = false;
};

class DiagnosticsBuilder
{
public:
    DiagnosticsSnapshot build(
        const RobotState& state,
        const RobotHealth& health,
        uint64_t now_ns) const;

    std::string toText(
        const DiagnosticsSnapshot& snapshot) const;

    std::string toJson(
        const DiagnosticsSnapshot& snapshot) const;
};

}  // namespace booster_t2
