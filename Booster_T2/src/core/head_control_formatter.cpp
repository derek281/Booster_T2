#include "booster_t2/head_control_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
HeadControlFormatter::toText(
    const HeadCommandResult& r) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(4)

        << "type="
        << headCommandTypeToString(r.type)
        << "\n"

        << "status="
        << headCommandStatusToString(r.status)
        << "\n"

        << "command_authorized="
        << (r.command_authorized ? "true" : "false")
        << "\n"

        << "command_sent="
        << (r.command_sent ? "true" : "false")
        << "\n"

        << "pitch_rad="
        << r.requested_pitch_rad
        << "\n"

        << "yaw_rad="
        << r.requested_yaw_rad
        << "\n"

        << "time_millis="
        << r.requested_time_millis
        << "\n"

        << "pitch_direction="
        << r.requested_pitch_direction
        << "\n"

        << "yaw_direction="
        << r.requested_yaw_direction
        << "\n"

        << "rpc_code="
        << r.rpc_code
        << "\n"

        << "backend="
        << r.backend
        << "\n"

        << "message="
        << r.message
        << "\n";

    return out.str();
}

std::string
HeadControlFormatter::toJson(
    const HeadCommandResult& r) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"type\":\""
        << headCommandTypeToString(r.type)
        << "\","

        << "\"status\":\""
        << headCommandStatusToString(r.status)
        << "\","

        << "\"command_authorized\":"
        << (r.command_authorized ? "true" : "false")
        << ","

        << "\"command_sent\":"
        << (r.command_sent ? "true" : "false")
        << ","

        << "\"pitch_rad\":"
        << r.requested_pitch_rad
        << ","

        << "\"yaw_rad\":"
        << r.requested_yaw_rad
        << ","

        << "\"time_millis\":"
        << r.requested_time_millis
        << ","

        << "\"pitch_direction\":"
        << r.requested_pitch_direction
        << ","

        << "\"yaw_direction\":"
        << r.requested_yaw_direction
        << ","

        << "\"rpc_code\":"
        << r.rpc_code
        << ","

        << "\"backend\":\""
        << r.backend
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
