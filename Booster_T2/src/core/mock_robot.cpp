#include "booster_t2/mock_robot.hpp"

namespace booster_t2 {

bool MockRobot::initialize(const RobotConfig& config)
{
    config_ = config;

    state_.connected = true;
    state_.mode = "MOCK";
    state_.status = "READY";

    state_.imu.valid = true;

    state_.battery.valid = true;
    state_.battery.percentage = 100.0;
    state_.battery.voltage = 0.0;
    state_.battery.current = 0.0;

    state_.odom.valid = true;

    return true;
}

bool MockRobot::isConnected() const
{
    return state_.connected;
}

RobotState MockRobot::getState() const
{
    return state_;
}

void MockRobot::shutdown()
{
    state_.connected = false;
    state_.status = "SHUTDOWN";
}

bool MockRobot::commandsEnabled() const
{
    return config_.enable_commands;
}

bool MockRobot::stop()
{
    if (!commandsEnabled())
    {
        return false;
    }

    state_.odom.vx = 0.0;
    state_.odom.vy = 0.0;
    state_.odom.vyaw = 0.0;

    return true;
}

bool MockRobot::move(
    double vx,
    double vy,
    double vyaw)
{
    if (!commandsEnabled())
    {
        return false;
    }

    state_.odom.vx = vx;
    state_.odom.vy = vy;
    state_.odom.vyaw = vyaw;

    return true;
}

}  // namespace booster_t2
