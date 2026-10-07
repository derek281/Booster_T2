#pragma once

#include <cstdint>
#include <string>

#include "booster/robot/b1/b1_loco_client.hpp"

namespace booster_t2_ros_bridge
{

class BoosterSdkLocomotionBackend final
{
public:
    BoosterSdkLocomotionBackend() = default;

    bool Initialize(
        int domain_id,
        const std::string& network_interface,
        std::string& reason
    );

    bool Ready() const;

    bool EnsureWalkingMode(
        std::string& reason
    );

    bool MoveCommand(
        double vx,
        double vy,
        double vyaw,
        std::string& reason
    );

    bool StopCommand(
        std::string& reason
    );

private:
    booster::robot::b1::B1LocoClient client_;

    bool initialized_ = false;
    bool service_available_ = false;
    bool walking_mode_ready_ = false;
};

}  // namespace booster_t2_ros_bridge
