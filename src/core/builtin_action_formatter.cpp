#include "booster_t2/builtin_action_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
BuiltinActionFormatter::toText(
    const BuiltinActionResult& result) const
{
    std::ostringstream out;

    out
        << "type="
        << builtinActionTypeToString(result.type)
        << "\n"

        << "status="
        << builtinActionStatusToString(result.status)
        << "\n"

        << "authorized="
        << (result.authorized ? "true" : "false")
        << "\n"

        << "sent="
        << (result.sent ? "true" : "false")
        << "\n"

        << "rpc_code="
        << result.rpc_code
        << "\n"

        << "backend="
        << result.backend
        << "\n"

        << "message="
        << result.message
        << "\n";

    return out.str();
}

std::string
BuiltinActionFormatter::toJson(
    const BuiltinActionResult& result) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"type\":\""
        << builtinActionTypeToString(result.type)
        << "\","

        << "\"status\":\""
        << builtinActionStatusToString(result.status)
        << "\","

        << "\"authorized\":"
        << (result.authorized ? "true" : "false")
        << ","

        << "\"sent\":"
        << (result.sent ? "true" : "false")
        << ","

        << "\"rpc_code\":"
        << result.rpc_code
        << ","

        << "\"backend\":\""
        << result.backend
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
