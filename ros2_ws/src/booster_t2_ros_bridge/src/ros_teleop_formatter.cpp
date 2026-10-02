#include "booster_t2_ros_bridge/ros_teleop_formatter.hpp"

#include <sstream>


namespace booster_t2_ros_bridge
{


namespace
{


const char*
BoolText(
    bool value
)
{
    return value
        ? "true"
        : "false";
}


std::string
EscapeJson(
    const std::string& input
)
{
    std::ostringstream out;


    for(const char c : input)
    {
        switch(c)
        {
            case '\\':
                out << "\\\\";
                break;

            case '"':
                out << "\\\"";
                break;

            case '\n':
                out << "\\n";
                break;

            case '\r':
                out << "\\r";
                break;

            case '\t':
                out << "\\t";
                break;

            default:
                out << c;
                break;
        }
    }


    return out.str();
}


}


std::string
RosTeleopFormatter::FormatDecision(
    const RosTeleopDecision& decision
)
{
    std::ostringstream out;


    out
        << "{"
        << "\"valid\":"
        << BoolText(decision.valid)
        << ","
        << "\"deadman\":"
        << BoolText(decision.deadman)
        << ","
        << "\"execute_requested\":"
        << BoolText(decision.execute_requested)
        << ","
        << "\"watchdog_ok\":"
        << BoolText(decision.watchdog_ok)
        << ","
        << "\"limits_ok\":"
        << BoolText(decision.limits_ok)
        << ","
        << "\"finite\":"
        << BoolText(decision.finite)
        << ","
        << "\"stop_required\":"
        << BoolText(decision.stop_required)
        << ","
        << "\"dry_run_only\":"
        << BoolText(decision.dry_run_only)
        << ","
        << "\"command\":{"
        << "\"vx\":"
        << decision.command.vx
        << ","
        << "\"vy\":"
        << decision.command.vy
        << ","
        << "\"vyaw\":"
        << decision.command.vyaw
        << "},"
        << "\"reason\":\""
        << EscapeJson(
               decision.reason)
        << "\""
        << "}";


    return out.str();
}


}
