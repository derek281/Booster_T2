#include "booster_t2/state_store.hpp"

namespace booster_t2 {

void StateStore::reset()
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_ = RobotState{};
}

void StateStore::setConnected(bool connected)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.connected = connected;
}

void StateStore::setMode(const std::string& mode)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.mode = mode;
}

void StateStore::setStatus(const std::string& status)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.status = status;
}

void StateStore::updateImu(const ImuState& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.imu = state;
}

void StateStore::updateBattery(const BatteryState& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.battery = state;
}

void StateStore::updateOdometry(const OdomState& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.odom = state;
}

void StateStore::updateFallState(
    const FallState& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.fall = state;
}

void StateStore::updateRemoteController(
    const RemoteControllerState& state)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.remote_controller = state;
}

void StateStore::updateJoints(
    const std::vector<JointState>& joints,
    uint64_t timestamp_ns)
{
    std::lock_guard<std::mutex> lock(mutex_);

    state_.joints = joints;
    state_.joints_timestamp_ns = timestamp_ns;
}

RobotState StateStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return state_;
}

}  // namespace booster_t2
