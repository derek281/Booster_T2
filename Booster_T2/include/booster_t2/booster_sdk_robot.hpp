#pragma once

#include <memory>
#include <string>

#include "booster_t2/robot_interface.hpp"
#include "booster_t2/command_interface.hpp"

namespace booster {
namespace robot {
namespace b1 {
class B1LocoClient;
}
}
}

namespace booster_t2 {

class BoosterSdkRobot :
    public RobotInterface,
    public CommandInterface
{
public:
    BoosterSdkRobot();

    ~BoosterSdkRobot() override;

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

    bool hardwareEnabled() const;

    bool sdkTransportInitialized() const;

    const RobotConfig& config() const;

private:
    RobotConfig config_;
    RobotState state_;

    bool transport_initialized_ = false;

    std::unique_ptr<
        booster::robot::b1::B1LocoClient>
        loco_client_;
};

}  // namespace booster_t2
