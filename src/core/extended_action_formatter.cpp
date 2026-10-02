#include "booster_t2/extended_action_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
ExtendedActionFormatter::toText(
    const std::vector<ExtendedActionCapability>& catalog) const
{
    std::ostringstream out;

    for (const auto& item : catalog)
    {
        out
            << extendedActionToString(item.action)
            << " | "
            << actionCapabilityStateToString(item.state)
            << " | "
            << item.sdk_method
            << " | executable_section24="
            << (item.executable_in_section24 ? "true" : "false")
            << "\n";
    }

    return out.str();
}

std::string
ExtendedActionFormatter::toJson(
    const std::vector<ExtendedActionCapability>& catalog) const
{
    std::ostringstream out;

    out << "[";

    for (std::size_t i = 0; i < catalog.size(); ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        const auto& item = catalog[i];

        out
            << "{"
            << "\"action\":\""
            << extendedActionToString(item.action)
            << "\","
            << "\"state\":\""
            << actionCapabilityStateToString(item.state)
            << "\","
            << "\"sdk_method\":\""
            << item.sdk_method
            << "\","
            << "\"executable_section24\":"
            << (item.executable_in_section24 ? "true" : "false")
            << "}";
    }

    out << "]";

    return out.str();
}

}  // namespace booster_t2
