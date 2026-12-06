#include "booster_t2/lateral_motion_gate.hpp"

namespace booster_t2 {

bool LateralMotionGate::authorized(
    const LateralMotionRequest& request) const
{
    if (
        request.direction ==
        LateralDirection::STOP)
    {
        return
            request.enable_hardware &&
            request.enable_commands &&
            request.explicit_execute;
    }

    if (request.speed_mps <= 0.0F)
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
