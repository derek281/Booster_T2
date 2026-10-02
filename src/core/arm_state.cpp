#include "booster_t2/arm_state.hpp"

namespace booster_t2 {

const char* armSideToString(
    ArmSide side)
{
    switch (side)
    {
        case ArmSide::LEFT:
            return "LEFT";

        case ArmSide::RIGHT:
            return "RIGHT";
    }

    return "UNKNOWN";
}

const char* armStateHealthToString(
    ArmStateHealth health)
{
    switch (health)
    {
        case ArmStateHealth::UNKNOWN:
            return "UNKNOWN";

        case ArmStateHealth::OK:
            return "OK";

        case ArmStateHealth::STALE:
            return "STALE";

        case ArmStateHealth::DISCONNECTED:
            return "DISCONNECTED";

        case ArmStateHealth::INVALID:
            return "INVALID";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
