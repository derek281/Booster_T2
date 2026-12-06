#include "booster_t2/locomotion_supervisor_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
LocomotionSupervisorFormatter::toText(
    const LocomotionSupervisorDecision& d) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(4)

        << "status="
        << locomotionSupervisorStatusToString(d.status)
        << "\n"

        << "authorized="
        << (d.authorized ? "true" : "false")
        << "\n"

        << "finite="
        << (d.finite ? "true" : "false")
        << "\n"

        << "limits_ok="
        << (d.limits_ok ? "true" : "false")
        << "\n"

        << "duration_ok="
        << (d.duration_ok ? "true" : "false")
        << "\n"

        << "vx_mps="
        << d.command.vx_mps
        << "\n"

        << "vy_mps="
        << d.command.vy_mps
        << "\n"

        << "vyaw_rad_s="
        << d.command.vyaw_rad_s
        << "\n"

        << "duration_ms="
        << d.command.duration_ms
        << "\n"

        << "reason="
        << d.reason
        << "\n";

    return out.str();
}

std::string
LocomotionSupervisorFormatter::toJson(
    const LocomotionSupervisorDecision& d) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"status\":\""
        << locomotionSupervisorStatusToString(d.status)
        << "\","

        << "\"authorized\":"
        << (d.authorized ? "true" : "false")
        << ","

        << "\"finite\":"
        << (d.finite ? "true" : "false")
        << ","

        << "\"limits_ok\":"
        << (d.limits_ok ? "true" : "false")
        << ","

        << "\"duration_ok\":"
        << (d.duration_ok ? "true" : "false")
        << ","

        << "\"command\":{"

        << "\"vx\":"
        << d.command.vx_mps
        << ","

        << "\"vy\":"
        << d.command.vy_mps
        << ","

        << "\"vyaw\":"
        << d.command.vyaw_rad_s
        << ","

        << "\"duration_ms\":"
        << d.command.duration_ms

        << "},"

        << "\"reason\":\""
        << d.reason
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
