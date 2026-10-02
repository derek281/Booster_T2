#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

const char* omniMotionStatusToString(
    OmniMotionStatus status)
{
    switch (status)
    {
        case OmniMotionStatus::UNKNOWN:
            return "UNKNOWN";

        case OmniMotionStatus::BLOCKED:
            return "BLOCKED";

        case OmniMotionStatus::SUCCESS:
            return "SUCCESS";

        case OmniMotionStatus::INVALID_REQUEST:
            return "INVALID_REQUEST";

        case OmniMotionStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case OmniMotionStatus::RPC_ERROR:
            return "RPC_ERROR";

        case OmniMotionStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
