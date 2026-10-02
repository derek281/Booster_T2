#include "booster_t2/head_control.hpp"

namespace booster_t2 {

const char* headCommandTypeToString(
    HeadCommandType type)
{
    switch (type)
    {
        case HeadCommandType::NONE:
            return "NONE";

        case HeadCommandType::POSITION:
            return "POSITION";

        case HeadCommandType::POSITION_WITH_TIME:
            return "POSITION_WITH_TIME";

        case HeadCommandType::DIRECTION:
            return "DIRECTION";
    }

    return "UNKNOWN";
}

const char* headCommandStatusToString(
    HeadCommandStatus status)
{
    switch (status)
    {
        case HeadCommandStatus::UNKNOWN:
            return "UNKNOWN";

        case HeadCommandStatus::READY:
            return "READY";

        case HeadCommandStatus::BLOCKED:
            return "BLOCKED";

        case HeadCommandStatus::SUCCESS:
            return "SUCCESS";

        case HeadCommandStatus::INVALID_REQUEST:
            return "INVALID_REQUEST";

        case HeadCommandStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case HeadCommandStatus::RPC_ERROR:
            return "RPC_ERROR";

        case HeadCommandStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
