#pragma once

#include <mutex>

#include "booster_t2/robot_mode_status.hpp"

namespace booster_t2 {

class ModeStatusStore
{
public:
    void update(
        const RobotModeStatus& status);

    RobotModeStatus snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    RobotModeStatus status_;
};

}  // namespace booster_t2
