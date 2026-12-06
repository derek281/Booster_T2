#pragma once

#include <cstdint>
#include <filesystem>
#include <mutex>
#include <string>

#include "booster_t2/telemetry_formatter.hpp"
#include "booster_t2/telemetry_record.hpp"
#include "booster_t2/telemetry_validator.hpp"

namespace booster_t2 {

struct TelemetryLoggerConfig
{
    std::filesystem::path path =
        "logs/telemetry/telemetry.jsonl";

    /*
     * 10 MiB default active file.
     */
    std::uintmax_t max_file_bytes =
        10ULL * 1024ULL * 1024ULL;

    bool flush_each_write = true;

    bool create_parent_directories = true;

    /*
     * Recover the highest Section 30 sequence from the active
     * file and the deterministic .1 rotated file.
     */
    bool continue_sequence = true;
};

class TelemetryLogger
{
public:
    explicit TelemetryLogger(
        TelemetryLoggerConfig config);

    TelemetryWriteResult write(
        const TelemetryRecordInput& input);

    std::uint64_t nextSequence() const;

private:
    std::uint64_t recoverHighestSequence(
        const std::filesystem::path& path) const;

    bool ensureParentDirectory(
        std::string& reason) const;

    bool rotateIfNeeded(
        std::uintmax_t incoming_bytes,
        bool& rotated,
        TelemetryWriteStatus& status,
        std::string& reason);

    TelemetryLoggerConfig config_;

    TelemetryValidator validator_;
    TelemetryFormatter formatter_;

    mutable std::mutex mutex_;

    std::uint64_t next_sequence_ = 1;
};

}  // namespace booster_t2
