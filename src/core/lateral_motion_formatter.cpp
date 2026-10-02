#include "booster_t2/lateral_motion_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
LateralMotionFormatter::toText(
    const LateralMotionResult& r) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(4)

        << "direction="
        << lateralDirectionToString(r.direction)
        << "\n"

        << "status="
        << lateralMotionStatusToString(r.status)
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

        << "requested_speed_mps="
        << r.requested_speed_mps
        << "\n"

        << "commanded_vy_mps="
        << r.commanded_vy_mps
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

        << "backend="
        << r.backend
        << "\n"

        << "message="
        << r.message
        << "\n";

    return out.str();
}

std::string
LateralMotionFormatter::toJson(
    const LateralMotionResult& r) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"direction\":\""
        << lateralDirectionToString(r.direction)
        << "\","

        << "\"status\":\""
        << lateralMotionStatusToString(r.status)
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

        << "\"requested_speed_mps\":"
        << r.requested_speed_mps
        << ","

        << "\"commanded_vy_mps\":"
        << r.commanded_vy_mps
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

        << "\"backend\":\""
        << r.backend
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
