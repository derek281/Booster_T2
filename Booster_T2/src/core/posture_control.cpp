#include "booster_t2/posture_control.hpp"

namespace booster_t2 {

const char* postureCommandToString(
    PostureCommand command)
{
    switch (command)
    {
        case PostureCommand::NONE:
            return "NONE";

        case PostureCommand::ENTER_PREPARE:
            return "ENTER_PREPARE";

        case PostureCommand::GET_UP:
            return "GET_UP";
    }

    return "UNKNOWN";
}

const char* postureCommandStatusToString(
    PostureCommandStatus status)
{
    switch (status)
    {
        case PostureCommandStatus::UNKNOWN:
            return "UNKNOWN";

        case PostureCommandStatus::READY:
            return "READY";

        case PostureCommandStatus::BLOCKED:
            return "BLOCKED";

        case PostureCommandStatus::SUCCESS:
            return "SUCCESS";

        case PostureCommandStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case PostureCommandStatus::RPC_ERROR:
            return "RPC_ERROR";

        case PostureCommandStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
