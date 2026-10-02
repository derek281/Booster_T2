#include "booster_t2/turning_motion_gate.hpp"

namespace booster_t2 {

bool TurningMotionGate::authorized(
    const TurningMotionRequest& request) const
{
    if (
        request.direction ==
        TurningDirection::STOP)
    {
        return
            request.enable_hardware &&
            request.enable_commands &&
            request.explicit_execute;
    }

    if (request.yaw_rate_rad_s <= 0.0F)
    {
        return false;
    }

    if (request.duration_ms == 0)
    {
        return false;
    }

    return
        request.enable_hardware &&
        request.enable_commands &&
        request.explicit_execute;
}

}  // namespace booster_t2
