#include "booster_t2/booster_t2_wrapper_formatter.hpp"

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


const char*
BoolString(
    bool value
)
{
    return value
        ? "true"
        : "false";
}


}


std::string
BoosterT2WrapperFormatter::FormatStatus(
    const WrapperStatusSnapshot& status
)
{
    std::ostringstream out;


    out
        << "{"
        << "\"initialized\":"
        << BoolString(status.initialized)
        << ","
        << "\"execution_enabled\":"
        << BoolString(status.execution_enabled)
        << ","
        << "\"application_state\":\""
        << ApplicationStateMachine::StateName(
               status.application_state)
        << "\","
        << "\"backend_name\":\""
        << EscapeJson(
               status.backend_name)
        << "\","
        << "\"operation_count\":"
        << status.operation_count
        << "}";


    return out.str();
}


std::string
BoosterT2WrapperFormatter::FormatCapabilities(
    const WrapperCapabilities& capabilities
)
{
    std::ostringstream out;


    out
        << "{"
        << "\"read_only_state\":"
        << BoolString(capabilities.read_only_state)
        << ","
        << "\"posture\":"
        << BoolString(capabilities.posture)
        << ","
        << "\"locomotion\":"
        << BoolString(capabilities.locomotion)
        << ","
        << "\"builtin_action\":"
        << BoolString(capabilities.builtin_action)
        << ","
        << "\"head\":"
        << BoolString(capabilities.head)
        << ","
        << "\"gripper\":"
        << BoolString(capabilities.gripper)
        << ","
        << "\"dexterous_hand\":"
        << BoolString(capabilities.dexterous_hand)
        << "}";


    return out.str();
}


std::string
BoosterT2WrapperFormatter::FormatResult(
    const WrapperOperationResult& result
)
{
    std::ostringstream out;


    out
        << "{"
        << "\"sequence\":"
        << result.sequence
        << ","
        << "\"operation\":\""
        << BoosterT2Wrapper::OperationName(
               result.operation)
        << "\","
        << "\"code\":\""
        << BoosterT2Wrapper::ResultCodeName(
               result.code)
        << "\","
        << "\"accepted\":"
        << BoolString(result.accepted)
        << ","
        << "\"executed\":"
        << BoolString(result.executed)
        << ","
        << "\"reason\":\""
        << EscapeJson(result.reason)
        << "\""
        << "}";


    return out.str();
}


}
