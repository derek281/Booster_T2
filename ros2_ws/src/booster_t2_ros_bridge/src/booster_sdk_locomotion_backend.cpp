#include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp"

#include <cmath>
#include <sstream>

#include "booster/robot/channel/channel_factory.hpp"
#include "booster/robot/common/robot_shared.hpp"

namespace booster_t2_ros_bridge
{

bool
BoosterSdkLocomotionBackend::Initialize(
    int domain_id,
    const std::string& network_interface,
    std::string& reason
)
{
    if(network_interface.empty())
    {
        reason =
            "SDK network interface is empty";

        return false;
    }

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        network_interface
    );

    client_.Init();

    // Transport initialization must work before the robot is online.
    // Each RPC reports its own timeout/failure; discovery at startup must not
    // permanently disable commands when the robot later returns.
    initialized_ = true;
    walking_mode_ready_ = false;
    reason = "B1LocoClient transport initialized (robot availability checked by RPC)";

    return true;
}


bool
BoosterSdkLocomotionBackend::Ready() const
{
    return
        initialized_;
}


bool
BoosterSdkLocomotionBackend::EnsureWalkingMode(
    std::string& reason
)
{
    if(!Ready())
    {
        reason =
            "SDK locomotion backend not ready";

        return false;
    }

    if(walking_mode_ready_)
    {
        reason =
            "walking mode already ready";

        return true;
    }

    const int32_t rc =
        client_.ChangeMode(
            booster::robot::RobotMode::kWalking
        );

    if(rc != 0)
    {
        std::ostringstream stream;

        stream
            << "ChangeMode(kWalking) failed, rc="
            << rc;

        reason = stream.str();

        return false;
    }

    walking_mode_ready_ = true;

    reason =
        "walking mode ready";

    return true;
}


bool
BoosterSdkLocomotionBackend::MoveCommand(
    double vx,
    double vy,
    double vyaw,
    std::string& reason
)
{
    if(
        !std::isfinite(vx) ||
        !std::isfinite(vy) ||
        !std::isfinite(vyaw)
    )
    {
        reason =
            "non-finite velocity rejected";

        return false;
    }

    if(!Ready())
    {
        reason =
            "SDK locomotion backend not ready";

        return false;
    }

    if(!EnsureWalkingMode(reason))
    {
        return false;
    }

    const int32_t rc =
        client_.MoveCommand(
            static_cast<float>(vx),
            static_cast<float>(vy),
            static_cast<float>(vyaw)
        );

    if(rc != 0)
    {
        std::ostringstream stream;

        stream
            << "MoveCommand failed, rc="
            << rc;

        reason = stream.str();

        return false;
    }

    std::ostringstream stream;

    stream
        << "MoveCommand submitted"
        << " vx=" << vx
        << " vy=" << vy
        << " vyaw=" << vyaw;

    reason = stream.str();

    return true;
}



bool
BoosterSdkLocomotionBackend::StopCommand(
    std::string& reason
)
{
    if(!Ready())
    {
        reason =
            "SDK locomotion backend not ready";

        return false;
    }

    /*
     * High-level Booster factory locomotion STOP.
     *
     * Do not use:
     *   LowCmd
     *   joint control
     *   custom gait control
     *
     * The existing Booster T2 project uses Move(0,0,0)
     * as its high-level stop path.
     */
    const int32_t rc =
        client_.Move(
            0.0F,
            0.0F,
            0.0F
        );

    if(rc != 0)
    {
        std::ostringstream stream;

        stream
            << "Move(0,0,0) stop failed, rc="
            << rc;

        reason = stream.str();

        return false;
    }

    reason =
        "high-level zero-velocity stop submitted";

    return true;
}


}  // namespace booster_t2_ros_bridge
