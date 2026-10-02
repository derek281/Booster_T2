#include "booster_t2/dexterous_hand_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
DexterousHandFormatter::toText(
    const DexterousResult& result) const
{
    std::ostringstream out;

    out
        << "status="
        << dexterousStatusToString(result.status)
        << "\n"

        << "authorized="
        << (result.authorized ? "true" : "false")
        << "\n"

        << "sent="
        << (result.sent ? "true" : "false")
        << "\n"

        << "side="
        << dexterousSideToString(
               result.command.side)
        << "\n"

        << "hand_type="
        << dexterousHandTypeToString(
               result.command.hand_type)
        << "\n"

        << "axis_count="
        << result.command.axes.size()
        << "\n";

    for (const auto& axis : result.command.axes)
    {
        out
            << "axis["
            << axis.seq
            << "] angle="
            << axis.angle
            << " force="
            << axis.force
            << " speed="
            << axis.speed
            << "\n";
    }

    out
        << "rpc_code="
        << result.rpc_code
        << "\n"

        << "backend="
        << result.backend
        << "\n"

        << "reason="
        << result.reason
        << "\n";

    return out.str();
}

std::string
DexterousHandFormatter::toJson(
    const DexterousResult& result) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"status\":\""
        << dexterousStatusToString(
               result.status)
        << "\","

        << "\"authorized\":"
        << (result.authorized ? "true" : "false")
        << ","

        << "\"sent\":"
        << (result.sent ? "true" : "false")
        << ","

        << "\"side\":\""
        << dexterousSideToString(
               result.command.side)
        << "\","

        << "\"hand_type\":\""
        << dexterousHandTypeToString(
               result.command.hand_type)
        << "\","

        << "\"axes\":[";

    for (
        std::size_t i = 0;
        i < result.command.axes.size();
        ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        const auto& axis =
            result.command.axes[i];

        out
            << "{"
            << "\"seq\":"
            << axis.seq
            << ","
            << "\"angle\":"
            << axis.angle
            << ","
            << "\"force\":"
            << axis.force
            << ","
            << "\"speed\":"
            << axis.speed
            << "}";
    }

    out
        << "],"
        << "\"rpc_code\":"
        << result.rpc_code
        << "}";

    return out.str();
}

}  // namespace booster_t2
