#include "booster_t2/telemetry_validator.hpp"

#include <cctype>

namespace booster_t2 {

bool
TelemetryValidator::isValidSource(
    const std::string& source)
{
    if (
        source.empty() ||
        source.size() > 128)
    {
        return false;
    }

    for (const char c : source)
    {
        const unsigned char u =
            static_cast<unsigned char>(c);

        if (
            std::isalnum(u) ||
            c == '_' ||
            c == '-' ||
            c == '.' ||
            c == '/' ||
            c == ':')
        {
            continue;
        }

        return false;
    }

    return true;
}

bool
TelemetryValidator::isJsonObject(
    const std::string& text)
{
    std::size_t begin = 0;

    while (
        begin < text.size() &&
        std::isspace(
            static_cast<unsigned char>(
                text[begin])))
    {
        ++begin;
    }

    if (begin >= text.size())
    {
        return false;
    }

    std::size_t end =
        text.size();

    while (
        end > begin &&
        std::isspace(
            static_cast<unsigned char>(
                text[end - 1])))
    {
        --end;
    }

    if (
        end <= begin ||
        text[begin] != '{' ||
        text[end - 1] != '}')
    {
        return false;
    }

    bool in_string = false;
    bool escaped = false;

    int object_depth = 0;
    int array_depth = 0;

    for (
        std::size_t i = begin;
        i < end;
        ++i)
    {
        const char c =
            text[i];

        if (in_string)
        {
            if (escaped)
            {
                escaped = false;
                continue;
            }

            if (c == '\\')
            {
                escaped = true;
                continue;
            }

            if (c == '"')
            {
                in_string = false;
            }

            continue;
        }

        if (c == '"')
        {
            in_string = true;
            continue;
        }

        if (c == '{')
        {
            ++object_depth;
        }
        else if (c == '}')
        {
            --object_depth;

            if (object_depth < 0)
            {
                return false;
            }

            if (
                object_depth == 0 &&
                i != end - 1)
            {
                /*
                 * Prevent trailing non-whitespace content after
                 * the outer telemetry payload object.
                 */
                return false;
            }
        }
        else if (c == '[')
        {
            ++array_depth;
        }
        else if (c == ']')
        {
            --array_depth;

            if (array_depth < 0)
            {
                return false;
            }
        }
    }

    return
        !in_string &&
        !escaped &&
        object_depth == 0 &&
        array_depth == 0;
}

TelemetryWriteStatus
TelemetryValidator::validate(
    const TelemetryRecordInput& input,
    std::string& reason) const
{
    if (input.timestamp_ns == 0)
    {
        reason =
            "timestamp_ns must be non-zero";

        return
            TelemetryWriteStatus::
                INVALID_TIMESTAMP;
    }

    if (input.source.empty())
    {
        reason =
            "Telemetry source is empty";

        return
            TelemetryWriteStatus::
                EMPTY_SOURCE;
    }

    if (!isValidSource(input.source))
    {
        reason =
            "Telemetry source contains unsupported characters";

        return
            TelemetryWriteStatus::
                INVALID_SOURCE;
    }

    if (!isJsonObject(input.payload_json))
    {
        reason =
            "Telemetry payload must be one complete JSON object";

        return
            TelemetryWriteStatus::
                INVALID_PAYLOAD;
    }

    reason =
        "Telemetry input valid";

    return
        TelemetryWriteStatus::SUCCESS;
}

}  // namespace booster_t2
