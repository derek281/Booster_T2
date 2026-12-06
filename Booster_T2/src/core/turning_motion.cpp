#include "booster_t2/turning_motion.hpp"

namespace booster_t2 {

const char* turningDirectionToString(
    TurningDirection direction)
{
    switch (direction)
    {
        case TurningDirection::STOP:
            return "STOP";

        case TurningDirection::LEFT:
            return "LEFT";

        case TurningDirection::RIGHT:
            return "RIGHT";
    }

    return "UNKNOWN";
}

const char* turningMotionStatusToString(
    TurningMotionStatus status)
{
    switch (status)
    {
        case TurningMotionStatus::UNKNOWN:
            return "UNKNOWN";

        case TurningMotionStatus::BLOCKED:
            return "BLOCKED";

        case TurningMotionStatus::SUCCESS:
            return "SUCCESS";

        case TurningMotionStatus::INVALID_REQUEST:
            return "INVALID_REQUEST";

        case TurningMotionStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case TurningMotionStatus::RPC_ERROR:
            return "RPC_ERROR";

        case TurningMotionStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
