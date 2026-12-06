#include "booster_t2/posture_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string PostureFormatter::toText(
    const PostureCommandResult& r) const
{
    std::ostringstream out;

    out
        << "command="
        << postureCommandToString(r.command)
        << "\n"

        << "status="
        << postureCommandStatusToString(r.status)
        << "\n"

        << "command_authorized="
        << (r.command_authorized ? "true" : "false")
        << "\n"

        << "command_sent="
        << (r.command_sent ? "true" : "false")
        << "\n"

        << "rpc_code="
        << r.rpc_code
        << "\n"

        << "mode_before="
        << r.mode_before
        << "\n"

        << "mode_after="
        << r.mode_after
        << "\n"

        << "body_control_before="
        << r.body_control_before
        << "\n"

        << "body_control_after="
        << r.body_control_after
        << "\n"

        << "backend="
        << r.backend
        << "\n"

        << "message="
        << r.message
        << "\n";

    return out.str();
}

std::string PostureFormatter::toJson(
    const PostureCommandResult& r) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"command\":\""
        << postureCommandToString(r.command)
        << "\","

        << "\"status\":\""
        << postureCommandStatusToString(r.status)
        << "\","

        << "\"command_authorized\":"
        << (r.command_authorized ? "true" : "false")
        << ","

        << "\"command_sent\":"
        << (r.command_sent ? "true" : "false")
        << ","

        << "\"rpc_code\":"
        << r.rpc_code
        << ","

        << "\"mode_before\":"
        << r.mode_before
        << ","

        << "\"mode_after\":"
        << r.mode_after
        << ","

        << "\"body_control_before\":"
        << r.body_control_before
        << ","

        << "\"body_control_after\":"
        << r.body_control_after
        << ","

        << "\"backend\":\""
        << r.backend
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
