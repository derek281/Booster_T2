#include "booster_t2/mode_status_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string ModeStatusFormatter::toText(
    const RobotModeStatus& s) const
{
    std::ostringstream out;

    out
        << "query_state="
        << modeStatusQueryStateToString(
            s.query_state)
        << "\n"

        << "connected="
        << (s.connected ? "true" : "false")
        << "\n"

        << "mode_valid="
        << (s.mode_valid ? "true" : "false")
        << "\n"

        << "status_valid="
        << (s.status_valid ? "true" : "false")
        << "\n"

        << "current_mode="
        << s.current_mode
        << "\n"

        << "current_body_control="
        << s.current_body_control
        << "\n"

        << "action_count="
        << s.current_actions.size()
        << "\n"

        << "source="
        << s.source
        << "\n"

        << "message="
        << s.message
        << "\n";

    return out.str();
}

std::string ModeStatusFormatter::toJson(
    const RobotModeStatus& s) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"query_state\":\""
        << modeStatusQueryStateToString(
            s.query_state)
        << "\","

        << "\"connected\":"
        << (s.connected ? "true" : "false")
        << ","

        << "\"mode_valid\":"
        << (s.mode_valid ? "true" : "false")
        << ","

        << "\"status_valid\":"
        << (s.status_valid ? "true" : "false")
        << ","

        << "\"current_mode\":"
        << s.current_mode
        << ","

        << "\"current_body_control\":"
        << s.current_body_control
        << ","

        << "\"current_actions\":[";

    for (std::size_t i = 0;
         i < s.current_actions.size();
         ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        out << s.current_actions[i];
    }

    out
        << "],"

        << "\"source\":\""
        << s.source
        << "\","

        << "\"message\":\""
        << s.message
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
