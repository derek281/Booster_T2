#include "booster_t2/gripper_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
GripperFormatter::toText(
    const GripperResult& result) const
{
    std::ostringstream out;

    out
        << "status="
        << gripperStatusToString(result.status)
        << "\n"

        << "authorized="
        << (result.authorized ? "true" : "false")
        << "\n"

        << "sent="
        << (result.sent ? "true" : "false")
        << "\n"

        << "side="
        << gripperSideToString(result.command.side)
        << "\n"

        << "mode="
        << gripperModeToString(result.command.mode)
        << "\n"

        << "position="
        << result.command.position
        << "\n"

        << "force="
        << result.command.force
        << "\n"

        << "speed="
        << result.command.speed
        << "\n"

        << "rpc_code="
        << result.rpc_code
        << "\n"

        << "backend="
        << result.backend
        << "\n"

        << "reason="
        << result.reason
        << "\n";

    return out.str();
}

std::string
GripperFormatter::toJson(
    const GripperResult& result) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"status\":\""
        << gripperStatusToString(result.status)
        << "\","

        << "\"authorized\":"
        << (result.authorized ? "true" : "false")
        << ","

        << "\"sent\":"
        << (result.sent ? "true" : "false")
        << ","

        << "\"side\":\""
        << gripperSideToString(result.command.side)
        << "\","

        << "\"mode\":\""
        << gripperModeToString(result.command.mode)
        << "\","

        << "\"position\":"
        << result.command.position
        << ","

        << "\"force\":"
        << result.command.force
        << ","

        << "\"speed\":"
        << result.command.speed
        << ","

        << "\"rpc_code\":"
        << result.rpc_code

        << "}";

    return out.str();
}

}  // namespace booster_t2
