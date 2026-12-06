#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

const char* lateralDirectionToString(
    LateralDirection direction)
{
    switch (direction)
    {
        case LateralDirection::STOP:
            return "STOP";

        case LateralDirection::LEFT:
            return "LEFT";

        case LateralDirection::RIGHT:
            return "RIGHT";
    }

    return "UNKNOWN";
}

const char* lateralMotionStatusToString(
    LateralMotionStatus status)
{
    switch (status)
    {
        case LateralMotionStatus::UNKNOWN:
            return "UNKNOWN";

        case LateralMotionStatus::BLOCKED:
            return "BLOCKED";

        case LateralMotionStatus::SUCCESS:
            return "SUCCESS";

        case LateralMotionStatus::INVALID_REQUEST:
            return "INVALID_REQUEST";

        case LateralMotionStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case LateralMotionStatus::RPC_ERROR:
            return "RPC_ERROR";

        case LateralMotionStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
