#pragma once

#include "booster_t2/robot_interface.hpp"
#include "booster_t2/command_interface.hpp"

namespace booster_t2 {

class MockRobot :
    public RobotInterface,
    public CommandInterface
{
public:
    bool initialize(const RobotConfig& config) override;

    bool isConnected() const override;

    RobotState getState() const override;

    void shutdown() override;

    bool commandsEnabled() const override;

    bool stop() override;

    bool move(
        double vx,
        double vy,
        double vyaw) override;

private:
    RobotConfig config_;
    RobotState state_;
};

}  // namespace booster_t2
