#include "booster_t2/end_effector_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
EndEffectorFormatter::toText(
    const EndEffectorCapability& capability) const
{
    std::ostringstream out;

    out
        << "operation="
        << endEffectorOperationToString(
               capability.operation)
        << "\n"

        << "support="
        << endEffectorSupportToString(
               capability.support)
        << "\n"

        << "command_allowed="
        << (capability.command_allowed
                ? "true"
                : "false")
        << "\n"

        << "sdk_method="
        << capability.sdk_method
        << "\n"

        << "reason="
        << capability.reason
        << "\n";

    return out.str();
}

std::string
EndEffectorFormatter::toJson(
    const EndEffectorCapability& capability) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"operation\":\""
        << endEffectorOperationToString(
               capability.operation)
        << "\","

        << "\"support\":\""
        << endEffectorSupportToString(
               capability.support)
        << "\","

        << "\"command_allowed\":"
        << (capability.command_allowed
                ? "true"
                : "false")
        << ","

        << "\"sdk_method\":\""
        << capability.sdk_method
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
