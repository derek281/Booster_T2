#include "booster_t2/gripper_control.hpp"

namespace booster_t2 {

const char*
gripperSideToString(
    GripperSide side)
{
    switch (side)
    {
        case GripperSide::LEFT:
            return "LEFT";

        case GripperSide::RIGHT:
            return "RIGHT";
    }

    return "UNKNOWN";
}

const char*
gripperModeToString(
    GripperMode mode)
{
    switch (mode)
    {
        case GripperMode::POSITION:
            return "POSITION";

        case GripperMode::FORCE:
            return "FORCE";
    }

    return "UNKNOWN";
}

const char*
gripperStatusToString(
    GripperStatus status)
{
    switch (status)
    {
        case GripperStatus::UNKNOWN:
            return "UNKNOWN";

        case GripperStatus::READY:
            return "READY";

        case GripperStatus::BLOCKED:
            return "BLOCKED";

        case GripperStatus::SUCCESS:
            return "SUCCESS";

        case GripperStatus::INVALID_PARAMETER:
            return "INVALID_PARAMETER";

        case GripperStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case GripperStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";

        case GripperStatus::DAMPING_MODE:
            return "DAMPING_MODE";

        case GripperStatus::RPC_ERROR:
            return "RPC_ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
