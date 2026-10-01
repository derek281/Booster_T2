#pragma once

#include <mutex>

#include "booster_t2/robot_state.hpp"

namespace booster_t2 {

class StateStore
{
public:
    void reset();

    void setConnected(bool connected);

    void setMode(const std::string& mode);

    void setStatus(const std::string& status);

    void updateImu(const ImuState& state);

    void updateBattery(const BatteryState& state);

    void updateOdometry(const OdomState& state);

    void updateFallState(const FallState& state);

    void updateRemoteController(
        const RemoteControllerState& state);

    void updateJoints(
        const std::vector<JointState>& joints,
        uint64_t timestamp_ns = 0);

    RobotState snapshot() const;

private:
    mutable std::mutex mutex_;

    RobotState state_;
};

}  // namespace booster_t2
