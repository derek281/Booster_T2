#include "booster_t2/action_sequence_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
ActionSequenceFormatter::toText(
    const ActionSequenceResult& result) const
{
    std::ostringstream out;

    out
        << "sequence="
        << result.sequence_name
        << "\n"

        << "status="
        << actionSequenceStatusToString(
               result.status)
        << "\n"

        << "completed_steps="
        << result.completed_steps
        << "\n";

    for (const auto& step : result.steps)
    {
        out
            << "step["
            << step.index
            << "] "
            << step.name
            << " action="
            << extendedActionToString(
                   step.action)
            << " validation="
            << (
                step.validation_passed
                    ? "PASS"
                    : "BLOCKED"
               )
            << " execution="
            << (
                step.execution_succeeded
                    ? "SUCCESS"
                    : (
                        step.execution_attempted
                            ? "FAILED"
                            : "NOT_ATTEMPTED"
                      )
               )
            << "\n";
    }

    out
        << "reason="
        << result.reason
        << "\n";

    return out.str();
}

std::string
ActionSequenceFormatter::toJson(
    const ActionSequenceResult& result) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"sequence\":\""
        << result.sequence_name
        << "\","

        << "\"status\":\""
        << actionSequenceStatusToString(
               result.status)
        << "\","

        << "\"completed_steps\":"
        << result.completed_steps
        << ","

        << "\"steps\":[";

    for (
        std::size_t i = 0;
        i < result.steps.size();
        ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        const auto& step =
            result.steps[i];

        out
            << "{"
            << "\"index\":"
            << step.index
            << ","
            << "\"name\":\""
            << step.name
            << "\","
            << "\"action\":\""
            << extendedActionToString(
                   step.action)
            << "\","
            << "\"validation_passed\":"
            << (
                step.validation_passed
                    ? "true"
                    : "false"
               )
            << ","
            << "\"execution_attempted\":"
            << (
                step.execution_attempted
                    ? "true"
                    : "false"
               )
            << ","
            << "\"execution_succeeded\":"
            << (
                step.execution_succeeded
                    ? "true"
                    : "false"
               )
            << "}";
    }

    out
        << "]"
        << "}";

    return out.str();
}

}  // namespace booster_t2
