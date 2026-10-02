#include "booster_t2/action_validation_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
ActionValidationFormatter::toText(
    const ActionValidationResult& result) const
{
    std::ostringstream out;

    out
        << "action="
        << extendedActionToString(result.action)
        << "\n"

        << "capability_state="
        << actionCapabilityStateToString(
               result.capability_state)
        << "\n"

        << "status="
        << actionValidationStatusToString(
               result.status)
        << "\n"

        << "authorized="
        << (result.authorized ? "true" : "false")
        << "\n"

        << "sdk_method="
        << result.sdk_method
        << "\n"

        << "reason="
        << result.reason
        << "\n";

    return out.str();
}

std::string
ActionValidationFormatter::toJson(
    const ActionValidationResult& result) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"action\":\""
        << extendedActionToString(result.action)
        << "\","

        << "\"capability_state\":\""
        << actionCapabilityStateToString(
               result.capability_state)
        << "\","

        << "\"status\":\""
        << actionValidationStatusToString(
               result.status)
        << "\","

        << "\"authorized\":"
        << (result.authorized ? "true" : "false")
        << ","

        << "\"sdk_method\":\""
        << result.sdk_method
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
