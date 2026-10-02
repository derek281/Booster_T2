#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class TelemetryWriteStatus
{
    SUCCESS = 0,
    INVALID_TIMESTAMP,
    EMPTY_SOURCE,
    INVALID_SOURCE,
    INVALID_PAYLOAD,
    RECORD_TOO_LARGE,
    DIRECTORY_ERROR,
    SIZE_QUERY_ERROR,
    ROTATION_ERROR,
    OPEN_ERROR,
    WRITE_ERROR
};

const char* telemetryWriteStatusToString(
    TelemetryWriteStatus status);

struct TelemetryRecordInput
{
    std::uint64_t timestamp_ns = 0;

    std::string source;

    /*
     * Existing source formatter JSON.
     *
     * Section 30 preserves the source schema instead of
     * flattening every telemetry type into one giant struct.
     */
    std::string payload_json;
};

struct TelemetryRecord
{
    std::uint64_t timestamp_ns = 0;
    std::uint64_t sequence = 0;

    std::string source;
    std::string payload_json;
};

struct TelemetryWriteResult
{
    TelemetryWriteStatus status =
        TelemetryWriteStatus::WRITE_ERROR;

    bool written = false;
    bool rotated = false;

    std::uint64_t sequence = 0;

    std::string path;
    std::string reason;
};

}  // namespace booster_t2
