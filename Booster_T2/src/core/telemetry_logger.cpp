#include "booster_t2/telemetry_logger.hpp"

#include <algorithm>
#include <fstream>
#include <limits>

namespace booster_t2 {

namespace {

bool parseSequence(
    const std::string& line,
    std::uint64_t& value)
{
    const std::string key =
        "\"sequence\":";

    const auto pos =
        line.find(key);

    if (pos == std::string::npos)
    {
        return false;
    }

    std::size_t i =
        pos + key.size();

    while (
        i < line.size() &&
        (
            line[i] == ' ' ||
            line[i] == '\t'))
    {
        ++i;
    }

    if (
        i >= line.size() ||
        line[i] < '0' ||
        line[i] > '9')
    {
        return false;
    }

    std::uint64_t parsed = 0;

    while (
        i < line.size() &&
        line[i] >= '0' &&
        line[i] <= '9')
    {
        const unsigned digit =
            static_cast<unsigned>(
                line[i] - '0');

        if (
            parsed >
            (
                std::numeric_limits<
                    std::uint64_t>::max() -
                digit) /
                10ULL)
        {
            return false;
        }

        parsed =
            parsed * 10ULL +
            digit;

        ++i;
    }

    value = parsed;

    return true;
}

}  // namespace

TelemetryLogger::TelemetryLogger(
    TelemetryLoggerConfig config)
    : config_(
          std::move(config))
{
    if (!config_.continue_sequence)
    {
        return;
    }

    const auto rotated =
        std::filesystem::path(
            config_.path.string() +
            ".1");

    const std::uint64_t current_max =
        recoverHighestSequence(
            config_.path);

    const std::uint64_t rotated_max =
        recoverHighestSequence(
            rotated);

    const std::uint64_t highest =
        std::max(
            current_max,
            rotated_max);

    if (
        highest <
        std::numeric_limits<
            std::uint64_t>::max())
    {
        next_sequence_ =
            highest + 1ULL;
    }
}

std::uint64_t
TelemetryLogger::recoverHighestSequence(
    const std::filesystem::path& path) const
{
    std::ifstream input(path);

    if (!input)
    {
        return 0;
    }

    std::uint64_t highest = 0;

    std::string line;

    while (std::getline(input, line))
    {
        std::uint64_t sequence = 0;

        if (
            parseSequence(
                line,
                sequence))
        {
            highest =
                std::max(
                    highest,
                    sequence);
        }
    }

    return highest;
}

bool
TelemetryLogger::ensureParentDirectory(
    std::string& reason) const
{
    const auto parent =
        config_.path.parent_path();

    if (parent.empty())
    {
        return true;
    }

    std::error_code ec;

    if (
        std::filesystem::exists(
            parent,
            ec))
    {
        if (ec)
        {
            reason =
                "Unable to inspect telemetry parent directory";

            return false;
        }

        if (
            !std::filesystem::is_directory(
                parent,
                ec) ||
            ec)
        {
            reason =
                "Telemetry parent path is not a directory";

            return false;
        }

        return true;
    }

    if (!config_.create_parent_directories)
    {
        reason =
            "Telemetry parent directory does not exist";

        return false;
    }

    std::filesystem::create_directories(
        parent,
        ec);

    if (ec)
    {
        reason =
            "Unable to create telemetry parent directory";

        return false;
    }

    return true;
}

bool
TelemetryLogger::rotateIfNeeded(
    std::uintmax_t incoming_bytes,
    bool& rotated,
    TelemetryWriteStatus& status,
    std::string& reason)
{
    rotated = false;

    if (config_.max_file_bytes == 0)
    {
        return true;
    }

    if (
        incoming_bytes >
        config_.max_file_bytes)
    {
        status =
            TelemetryWriteStatus::
                RECORD_TOO_LARGE;

        reason =
            "Telemetry record exceeds configured file-size limit";

        return false;
    }

    std::error_code ec;

    if (
        !std::filesystem::exists(
            config_.path,
            ec))
    {
        if (ec)
        {
            status =
                TelemetryWriteStatus::
                    SIZE_QUERY_ERROR;

            reason =
                "Unable to inspect telemetry file";

            return false;
        }

        return true;
    }

    const auto current_size =
        std::filesystem::file_size(
            config_.path,
            ec);

    if (ec)
    {
        status =
            TelemetryWriteStatus::
                SIZE_QUERY_ERROR;

        reason =
            "Unable to query telemetry file size";

        return false;
    }

    if (
        current_size == 0 ||
        current_size + incoming_bytes <=
            config_.max_file_bytes)
    {
        return true;
    }

    const auto rotated_path =
        std::filesystem::path(
            config_.path.string() +
            ".1");

    if (
        std::filesystem::exists(
            rotated_path,
            ec))
    {
        if (ec)
        {
            status =
                TelemetryWriteStatus::
                    ROTATION_ERROR;

            reason =
                "Unable to inspect rotated telemetry file";

            return false;
        }

        std::filesystem::remove(
            rotated_path,
            ec);

        if (ec)
        {
            status =
                TelemetryWriteStatus::
                    ROTATION_ERROR;

            reason =
                "Unable to remove previous rotated telemetry file";

            return false;
        }
    }

    std::filesystem::rename(
        config_.path,
        rotated_path,
        ec);

    if (ec)
    {
        status =
            TelemetryWriteStatus::
                ROTATION_ERROR;

        reason =
            "Unable to rotate telemetry file";

        return false;
    }

    rotated = true;

    return true;
}

TelemetryWriteResult
TelemetryLogger::write(
    const TelemetryRecordInput& input)
{
    std::lock_guard<std::mutex>
        lock(mutex_);

    TelemetryWriteResult result;

    result.path =
        config_.path.string();

    std::string reason;

    const auto validation =
        validator_.validate(
            input,
            reason);

    if (
        validation !=
        TelemetryWriteStatus::SUCCESS)
    {
        result.status =
            validation;

        result.reason =
            reason;

        return result;
    }

    if (!ensureParentDirectory(reason))
    {
        result.status =
            TelemetryWriteStatus::
                DIRECTORY_ERROR;

        result.reason =
            reason;

        return result;
    }

    TelemetryRecord record;

    record.timestamp_ns =
        input.timestamp_ns;

    record.sequence =
        next_sequence_;

    record.source =
        input.source;

    record.payload_json =
        input.payload_json;

    const std::string line =
        formatter_.recordToJson(
            record);

    bool rotated = false;

    TelemetryWriteStatus size_status =
        TelemetryWriteStatus::SUCCESS;

    if (
        !rotateIfNeeded(
            line.size() + 1ULL,
            rotated,
            size_status,
            reason))
    {
        result.status =
            size_status;

        result.rotated =
            rotated;

        result.sequence =
            record.sequence;

        result.reason =
            reason;

        return result;
    }

    std::ofstream output(
        config_.path,
        std::ios::out |
        std::ios::app);

    if (!output)
    {
        result.status =
            TelemetryWriteStatus::
                OPEN_ERROR;

        result.rotated =
            rotated;

        result.sequence =
            record.sequence;

        result.reason =
            "Unable to open telemetry file";

        return result;
    }

    output
        << line
        << '\n';

    if (config_.flush_each_write)
    {
        output.flush();
    }

    if (!output)
    {
        result.status =
            TelemetryWriteStatus::
                WRITE_ERROR;

        result.rotated =
            rotated;

        result.sequence =
            record.sequence;

        result.reason =
            "Telemetry write failed";

        return result;
    }

    result.status =
        TelemetryWriteStatus::SUCCESS;

    result.written = true;
    result.rotated = rotated;

    result.sequence =
        record.sequence;

    result.reason =
        "Telemetry record written";

    ++next_sequence_;

    return result;
}

std::uint64_t
TelemetryLogger::nextSequence() const
{
    std::lock_guard<std::mutex>
        lock(mutex_);

    return next_sequence_;
}

}  // namespace booster_t2
