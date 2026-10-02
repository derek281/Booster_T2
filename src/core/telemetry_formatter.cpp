#include "booster_t2/telemetry_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
TelemetryFormatter::escapeJsonString(
    const std::string& input)
{
    std::ostringstream out;

    for (const unsigned char c : input)
    {
        switch (c)
        {
            case '"':
                out << "\\\"";
                break;

            case '\\':
                out << "\\\\";
                break;

            case '\b':
                out << "\\b";
                break;

            case '\f':
                out << "\\f";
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
            {
                if (c < 0x20)
                {
                    out
                        << "\\u"
                        << std::hex
                        << std::setw(4)
                        << std::setfill('0')
                        << static_cast<int>(c)
                        << std::dec;
                }
                else
                {
                    out
                        << static_cast<char>(c);
                }

                break;
            }
        }
    }

    return out.str();
}

std::string
TelemetryFormatter::recordToJson(
    const TelemetryRecord& record) const
{
    std::ostringstream out;

    out
        << "{"
        << "\"timestamp_ns\":"
        << record.timestamp_ns
        << ","
        << "\"sequence\":"
        << record.sequence
        << ","
        << "\"source\":\""
        << escapeJsonString(
               record.source)
        << "\","
        << "\"payload\":"
        << record.payload_json
        << "}";

    return out.str();
}

std::string
TelemetryFormatter::resultToJson(
    const TelemetryWriteResult& result) const
{
    std::ostringstream out;

    out
        << "{"
        << "\"status\":\""
        << telemetryWriteStatusToString(
               result.status)
        << "\","
        << "\"written\":"
        << (
            result.written
                ? "true"
                : "false")
        << ","
        << "\"rotated\":"
        << (
            result.rotated
                ? "true"
                : "false")
        << ","
        << "\"sequence\":"
        << result.sequence
        << ","
        << "\"path\":\""
        << escapeJsonString(
               result.path)
        << "\","
        << "\"reason\":\""
        << escapeJsonString(
               result.reason)
        << "\""
        << "}";

    return out.str();
}

}  // namespace booster_t2
