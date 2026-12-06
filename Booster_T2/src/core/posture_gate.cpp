#include "booster_t2/posture_gate.hpp"

namespace booster_t2 {

bool PostureGate::authorized(
    const PostureCommandRequest& request) const
{
    if (
        request.command ==
        PostureCommand::NONE)
    {
        return false;
    }

    return
        request.enable_hardware &&
        request.enable_commands &&
        request.explicit_execute;
}

}  // namespace booster_t2
