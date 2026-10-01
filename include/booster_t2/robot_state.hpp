#pragma once

#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2 {

struct ImuState
{
    double roll = 0.0;
    double pitch = 0.0;
    double yaw = 0.0;

    double angular_velocity_x = 0.0;
    double angular_velocity_y = 0.0;
    double angular_velocity_z = 0.0;

    double linear_acceleration_x = 0.0;
    double linear_acceleration_y = 0.0;
    double linear_acceleration_z = 0.0;

    bool valid = false;
};

struct BatteryState
{
    double percentage = 0.0;
    double voltage = 0.0;
    double current = 0.0;

    bool valid = false;
};

struct OdomState
{
    double x = 0.0;
    double y = 0.0;
    double yaw = 0.0;

    double vx = 0.0;
    double vy = 0.0;
    double vyaw = 0.0;

    bool valid = false;
};

struct JointState
{
    std::string name;

    double position = 0.0;
    double velocity = 0.0;
    double effort = 0.0;
};

struct RobotState
{
    bool connected = false;

    std::string mode = "UNKNOWN";
    std::string status = "OFFLINE";

    ImuState imu;
    BatteryState battery;
    OdomState odom;

    std::vector<JointState> joints;

    uint64_t timestamp_ns = 0;
};

}  // namespace booster_t2
