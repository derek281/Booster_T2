#include "booster_t2/omni_motion_gate.hpp"

namespace booster_t2 {

bool OmniMotionGate::authorized(
    const OmniMotionRequest& request) const
{
    const bool nonzero_command =
        request.vx_mps != 0.0F ||
        request.vy_mps != 0.0F ||
        request.vyaw_rad_s != 0.0F;

    if (!nonzero_command)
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
