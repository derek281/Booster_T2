#pragma once

#include "booster_t2/robot_config.hpp"
#include "booster_t2/robot_state.hpp"

namespace booster_t2 {

class RobotInterface
{
public:
    virtual ~RobotInterface() = default;

    virtual bool initialize(const RobotConfig& config) = 0;

    virtual bool isConnected() const = 0;

    virtual RobotState getState() const = 0;

    virtual void shutdown() = 0;
};

}  // namespace booster_t2
