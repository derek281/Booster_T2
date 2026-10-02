#include "booster_t2/action_validation.hpp"

namespace booster_t2 {

const char*
actionValidationStatusToString(
    ActionValidationStatus status)
{
    switch (status)
    {
        case ActionValidationStatus::UNKNOWN:
            return "UNKNOWN";

        case ActionValidationStatus::AUTHORIZED:
            return "AUTHORIZED";

        case ActionValidationStatus::
            BLOCKED_UNSUPPORTED_T2:
            return "BLOCKED_UNSUPPORTED_T2";

        case ActionValidationStatus::
            BLOCKED_POLICY:
            return "BLOCKED_POLICY";

        case ActionValidationStatus::
            BLOCKED_ALREADY_COVERED:
            return "BLOCKED_ALREADY_COVERED";

        case ActionValidationStatus::
            BLOCKED_COMMANDS_DISABLED:
            return "BLOCKED_COMMANDS_DISABLED";

        case ActionValidationStatus::
            BLOCKED_EXECUTE_NOT_CONFIRMED:
            return "BLOCKED_EXECUTE_NOT_CONFIRMED";

        case ActionValidationStatus::
            BLOCKED_SERVICE_UNAVAILABLE:
            return "BLOCKED_SERVICE_UNAVAILABLE";

        case ActionValidationStatus::
            BLOCKED_MODE_UNKNOWN:
            return "BLOCKED_MODE_UNKNOWN";

        case ActionValidationStatus::
            BLOCKED_MODE_UNACCEPTABLE:
            return "BLOCKED_MODE_UNACCEPTABLE";

        case ActionValidationStatus::
            BLOCKED_MISSING_ARTIFACT:
            return "BLOCKED_MISSING_ARTIFACT";

        case ActionValidationStatus::
            BLOCKED_MISSING_TID:
            return "BLOCKED_MISSING_TID";

        case ActionValidationStatus::
            BLOCKED_CONFIGURATION_UNVERIFIED:
            return "BLOCKED_CONFIGURATION_UNVERIFIED";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
