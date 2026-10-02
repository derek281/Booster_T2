#include "booster_t2/builtin_action.hpp"

namespace booster_t2 {

const char* builtinActionTypeToString(
    BuiltinActionType type)
{
    switch (type)
    {
        case BuiltinActionType::NONE:
            return "NONE";

        case BuiltinActionType::WAVE_HAND:
            return "WAVE_HAND";

        case BuiltinActionType::HANDSHAKE:
            return "HANDSHAKE";

        case BuiltinActionType::HAND_ON_CHEST_GREETING:
            return "HAND_ON_CHEST_GREETING";

        case BuiltinActionType::BOW_AND_ARROW:
            return "BOW_AND_ARROW";

        case BuiltinActionType::CHARLESTON_DANCE:
            return "CHARLESTON_DANCE";
    }

    return "UNKNOWN";
}

const char* builtinActionStatusToString(
    BuiltinActionStatus status)
{
    switch (status)
    {
        case BuiltinActionStatus::UNKNOWN:
            return "UNKNOWN";

        case BuiltinActionStatus::READY:
            return "READY";

        case BuiltinActionStatus::BLOCKED:
            return "BLOCKED";

        case BuiltinActionStatus::SUCCESS:
            return "SUCCESS";

        case BuiltinActionStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case BuiltinActionStatus::RPC_ERROR:
            return "RPC_ERROR";

        case BuiltinActionStatus::NOT_IMPLEMENTED:
            return "NOT_IMPLEMENTED";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
