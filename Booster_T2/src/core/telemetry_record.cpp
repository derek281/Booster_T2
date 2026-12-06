#include "booster_t2/telemetry_record.hpp"

namespace booster_t2 {

const char*
telemetryWriteStatusToString(
    TelemetryWriteStatus status)
{
    switch (status)
    {
        case TelemetryWriteStatus::SUCCESS:
            return "SUCCESS";

        case TelemetryWriteStatus::INVALID_TIMESTAMP:
            return "INVALID_TIMESTAMP";

        case TelemetryWriteStatus::EMPTY_SOURCE:
            return "EMPTY_SOURCE";

        case TelemetryWriteStatus::INVALID_SOURCE:
            return "INVALID_SOURCE";

        case TelemetryWriteStatus::INVALID_PAYLOAD:
            return "INVALID_PAYLOAD";

        case TelemetryWriteStatus::RECORD_TOO_LARGE:
            return "RECORD_TOO_LARGE";

        case TelemetryWriteStatus::DIRECTORY_ERROR:
            return "DIRECTORY_ERROR";

        case TelemetryWriteStatus::SIZE_QUERY_ERROR:
            return "SIZE_QUERY_ERROR";

        case TelemetryWriteStatus::ROTATION_ERROR:
            return "ROTATION_ERROR";

        case TelemetryWriteStatus::OPEN_ERROR:
            return "OPEN_ERROR";

        case TelemetryWriteStatus::WRITE_ERROR:
            return "WRITE_ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
