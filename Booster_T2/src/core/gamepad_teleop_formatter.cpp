#include "booster_t2/gamepad_teleop_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
GamepadTeleopFormatter::toText(
    const GamepadTeleopDecision& d) const
{
    std::ostringstream out;

    out
        << "status="
        << gamepadTeleopStatusToString(
               d.status)
        << "\n"

        << "vx_mps="
        << std::fixed
        << std::setprecision(4)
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

        << "supervisor_evaluated="
        << (
            d.supervisor_evaluated
                ? "true"
                : "false")
        << "\n"

        << "motion_authorized="
        << (
            d.motion_authorized
                ? "true"
                : "false")
        << "\n"

        << "stop_required="
        << (
            d.stop_required
                ? "true"
                : "false")
        << "\n"

        << "reason="
        << d.reason
        << "\n";

    return out.str();
}

std::string
GamepadTeleopFormatter::toJson(
    const GamepadTeleopDecision& d) const
{
    std::ostringstream out;

    out
        << "{"
        << "\"status\":\""
        << gamepadTeleopStatusToString(
               d.status)
        << "\","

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

        << "\"supervisor_evaluated\":"
        << (
            d.supervisor_evaluated
                ? "true"
                : "false")
        << ","

        << "\"motion_authorized\":"
        << (
            d.motion_authorized
                ? "true"
                : "false")
        << ","

        << "\"stop_required\":"
        << (
            d.stop_required
                ? "true"
                : "false")
        << "}";

    return out.str();
}

}  // namespace booster_t2
