#include "booster_t2/linear_motion.hpp"

namespace booster_t2 {

const char* linearMotionDirectionToString(
    LinearMotionDirection direction)
{
    switch (direction)
    {
        case LinearMotionDirection::STOP:
            return "STOP";

        case LinearMotionDirection::FORWARD:
            return "FORWARD";

        case LinearMotionDirection::BACKWARD:
            return "BACKWARD";
    }

    return "UNKNOWN";
}

const char* linearMotionStatusToString(
    LinearMotionStatus status)
{
    switch (status)
    {
        case LinearMotionStatus::UNKNOWN:
            return "UNKNOWN";

        case LinearMotionStatus::READY:
            return "READY";

        case LinearMotionStatus::BLOCKED:
            return "BLOCKED";

        case LinearMotionStatus::SUCCESS:
            return "SUCCESS";

        case LinearMotionStatus::INVALID_REQUEST:
            return "INVALID_REQUEST";

        case LinearMotionStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case LinearMotionStatus::RPC_ERROR:
            return "RPC_ERROR";

        case LinearMotionStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
