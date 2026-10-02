#include "booster_t2/turning_motion_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
TurningMotionFormatter::toText(
    const TurningMotionResult& r) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(4)

        << "direction="
        << turningDirectionToString(r.direction)
        << "\n"

        << "status="
        << turningMotionStatusToString(r.status)
        << "\n"

        << "command_authorized="
        << (r.command_authorized ? "true" : "false")
        << "\n"

        << "command_sent="
        << (r.command_sent ? "true" : "false")
        << "\n"

        << "stop_sent="
        << (r.stop_sent ? "true" : "false")
        << "\n"

        << "requested_yaw_rate_rad_s="
        << r.requested_yaw_rate_rad_s
        << "\n"

        << "commanded_vyaw_rad_s="
        << r.commanded_vyaw_rad_s
        << "\n"

        << "duration_ms="
        << r.duration_ms
        << "\n"

        << "walking_mode_rpc_code="
        << r.walking_mode_rpc_code
        << "\n"

        << "move_rpc_code="
        << r.move_rpc_code
        << "\n"

        << "stop_rpc_code="
        << r.stop_rpc_code
        << "\n"

        << "prepare_mode_rpc_code="
        << r.prepare_mode_rpc_code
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
TurningMotionFormatter::toJson(
    const TurningMotionResult& r) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"direction\":\""
        << turningDirectionToString(r.direction)
        << "\","

        << "\"status\":\""
        << turningMotionStatusToString(r.status)
        << "\","

        << "\"command_authorized\":"
        << (r.command_authorized ? "true" : "false")
        << ","

        << "\"command_sent\":"
        << (r.command_sent ? "true" : "false")
        << ","

        << "\"stop_sent\":"
        << (r.stop_sent ? "true" : "false")
        << ","

        << "\"requested_yaw_rate_rad_s\":"
        << r.requested_yaw_rate_rad_s
        << ","

        << "\"commanded_vyaw_rad_s\":"
        << r.commanded_vyaw_rad_s
        << ","

        << "\"duration_ms\":"
        << r.duration_ms
        << ","

        << "\"walking_mode_rpc_code\":"
        << r.walking_mode_rpc_code
        << ","

        << "\"move_rpc_code\":"
        << r.move_rpc_code
        << ","

        << "\"stop_rpc_code\":"
        << r.stop_rpc_code
        << ","

        << "\"prepare_mode_rpc_code\":"
        << r.prepare_mode_rpc_code
        << ","

        << "\"backend\":\""
        << r.backend
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
