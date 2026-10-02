#include "booster_t2/keyboard_teleop_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
KeyboardTeleopFormatter::toText(
    const KeyboardTeleopDecision& d) const
{
    std::ostringstream out;

    out
        << "action="
        << keyboardTeleopActionToString(
               d.event.action)
        << "\n"

        << "key_code="
        << static_cast<int>(
               static_cast<unsigned char>(
                   d.event.key))
        << "\n"

        << "vx_mps="
        << std::fixed
        << std::setprecision(4)
        << d.event.command.vx_mps
        << "\n"

        << "vy_mps="
        << d.event.command.vy_mps
        << "\n"

        << "vyaw_rad_s="
        << d.event.command.vyaw_rad_s
        << "\n"

        << "duration_ms="
        << d.event.command.duration_ms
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

        << "quit_requested="
        << (
            d.quit_requested
                ? "true"
                : "false")
        << "\n"

        << "reason="
        << d.reason
        << "\n";

    return out.str();
}

std::string
KeyboardTeleopFormatter::toJson(
    const KeyboardTeleopDecision& d) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"action\":\""
        << keyboardTeleopActionToString(
               d.event.action)
        << "\","

        << "\"key_code\":"
        << static_cast<int>(
               static_cast<unsigned char>(
                   d.event.key))
        << ","

        << "\"command\":{"
        << "\"vx\":"
        << d.event.command.vx_mps
        << ","
        << "\"vy\":"
        << d.event.command.vy_mps
        << ","
        << "\"vyaw\":"
        << d.event.command.vyaw_rad_s
        << ","
        << "\"duration_ms\":"
        << d.event.command.duration_ms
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
        << ","

        << "\"quit_requested\":"
        << (
            d.quit_requested
                ? "true"
                : "false")
        << "}";

    return out.str();
}

}  // namespace booster_t2
