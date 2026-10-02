#include "booster_t2/application_state_formatter.hpp"

#include <sstream>


namespace booster_t2
{


namespace
{


std::string EscapeJson(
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
ApplicationStateFormatter::FormatState(
    const ApplicationStateMachine& machine
)
{
    std::ostringstream out;


    out
        << "{"
        << "\"state\":\""
        << ApplicationStateMachine::StateName(
               machine.State())
        << "\","
        << "\"terminal\":"
        << (
            machine.IsTerminal()
                ? "true"
                : "false"
           )
        << ","
        << "\"last_reason\":\""
        << EscapeJson(
               machine.LastReason())
        << "\","
        << "\"transition_count\":"
        << machine.History().size()
        << "}";


    return out.str();
}


std::string
ApplicationStateFormatter::FormatTransition(
    const ApplicationTransition& transition
)
{
    std::ostringstream out;


    out
        << "{"
        << "\"sequence\":"
        << transition.sequence
        << ","
        << "\"from\":\""
        << ApplicationStateMachine::StateName(
               transition.from)
        << "\","
        << "\"to\":\""
        << ApplicationStateMachine::StateName(
               transition.to)
        << "\","
        << "\"accepted\":"
        << (
            transition.accepted
                ? "true"
                : "false"
           )
        << ","
        << "\"reason\":\""
        << EscapeJson(
               transition.reason)
        << "\""
        << "}";


    return out.str();
}


}
