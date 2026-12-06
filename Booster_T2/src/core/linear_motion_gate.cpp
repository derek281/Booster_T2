#include "booster_t2/linear_motion_gate.hpp"

namespace booster_t2 {

bool LinearMotionGate::authorized(
    const LinearMotionRequest& request) const
{
    if (
        request.direction ==
        LinearMotionDirection::STOP)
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
