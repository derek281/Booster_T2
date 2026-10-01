#pragma once

#include <cstdint>
#include <string>

#include "booster_t2/robot_state.hpp"

namespace booster_t2 {

enum class HealthStatus
{
    UNKNOWN = 0,
    OK,
    STALE,
    DISCONNECTED
};

struct StreamHealth
{
    HealthStatus status = HealthStatus::UNKNOWN;

    uint64_t age_ns = 0;

    bool valid = false;
};

struct RobotHealth
{
    HealthStatus overall = HealthStatus::UNKNOWN;

    StreamHealth imu;
    StreamHealth battery;
    StreamHealth odometry;
    StreamHealth fall;
    StreamHealth remote_controller;
    StreamHealth joints;

    bool connected = false;
};

struct HealthThresholds
{
    uint64_t imu_timeout_ns = 500000000ULL;
    uint64_t battery_timeout_ns = 5000000000ULL;
    uint64_t odom_timeout_ns = 1000000000ULL;
    uint64_t fall_timeout_ns = 1000000000ULL;
    uint64_t remote_timeout_ns = 1000000000ULL;
    uint64_t joints_timeout_ns = 1000000000ULL;
};

const char* toString(HealthStatus status);

}  // namespace booster_t2
