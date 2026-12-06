#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

#include "booster_t2/telemetry_formatter.hpp"
#include "booster_t2/telemetry_logger.hpp"

namespace {

std::vector<std::string>
readLines(
    const std::filesystem::path& path)
{
    std::vector<std::string> lines;

    std::ifstream input(path);

    std::string line;

    while (std::getline(input, line))
    {
        if (!line.empty())
        {
            lines.push_back(line);
        }
    }

    return lines;
}

}  // namespace

int main()
{
    using namespace booster_t2;

    const std::filesystem::path root =
        "/tmp/booster_t2_section30_test";

    std::error_code ec;

    std::filesystem::remove_all(
        root,
        ec);

    const auto path =
        root /
        "telemetry.jsonl";

    TelemetryLoggerConfig config;

    config.path = path;
    config.max_file_bytes =
        1024ULL * 1024ULL;

    TelemetryLogger logger(config);

    /*
     * Timestamp validation.
     */
    TelemetryRecordInput bad_timestamp;

    bad_timestamp.timestamp_ns = 0;
    bad_timestamp.source = "imu";
    bad_timestamp.payload_json =
        "{\"valid\":true}";

    if (
        logger.write(
            bad_timestamp).status !=
        TelemetryWriteStatus::
            INVALID_TIMESTAMP)
    {
        std::cerr
            << "[FAIL] timestamp validation"
            << std::endl;

        return 1;
    }

    /*
     * Empty source rejection.
     */
    TelemetryRecordInput empty_source;

    empty_source.timestamp_ns = 100;
    empty_source.payload_json =
        "{\"valid\":true}";

    if (
        logger.write(
            empty_source).status !=
        TelemetryWriteStatus::
            EMPTY_SOURCE)
    {
        std::cerr
            << "[FAIL] empty source rejection"
            << std::endl;

        return 1;
    }

    /*
     * Unsupported source characters.
     */
    TelemetryRecordInput invalid_source;

    invalid_source.timestamp_ns = 101;
    invalid_source.source =
        "bad source";

    invalid_source.payload_json =
        "{\"valid\":true}";

    if (
        logger.write(
            invalid_source).status !=
        TelemetryWriteStatus::
            INVALID_SOURCE)
    {
        std::cerr
            << "[FAIL] invalid source rejection"
            << std::endl;

        return 1;
    }

    /*
     * Malformed / incomplete payload.
     */
    TelemetryRecordInput malformed;

    malformed.timestamp_ns = 102;
    malformed.source = "imu";

    malformed.payload_json =
        "{\"valid\":true";

    if (
        logger.write(
            malformed).status !=
        TelemetryWriteStatus::
            INVALID_PAYLOAD)
    {
        std::cerr
            << "[FAIL] malformed payload rejection"
            << std::endl;

        return 1;
    }

    /*
     * Three different telemetry source schemas.
     */
    TelemetryRecordInput imu;

    imu.timestamp_ns = 1000000001ULL;
    imu.source = "imu";
    imu.payload_json =
        "{\"valid\":true,\"roll\":0.1}";

    TelemetryRecordInput odom;

    odom.timestamp_ns = 1000000002ULL;
    odom.source = "odometry";
    odom.payload_json =
        "{\"x\":1.25,\"y\":-0.5}";

    TelemetryRecordInput gamepad;

    gamepad.timestamp_ns = 1000000003ULL;
    gamepad.source = "gamepad_teleop";
    gamepad.payload_json =
        "{\"motion_authorized\":false,\"stop_required\":true}";

    const auto r1 =
        logger.write(imu);

    const auto r2 =
        logger.write(odom);

    const auto r3 =
        logger.write(gamepad);

    if (
        !r1.written ||
        !r2.written ||
        !r3.written ||
        r1.sequence != 1 ||
        r2.sequence != 2 ||
        r3.sequence != 3)
    {
        std::cerr
            << "[FAIL] monotonic sequence"
            << std::endl;

        return 1;
    }

    const auto lines =
        readLines(path);

    if (lines.size() != 3)
    {
        std::cerr
            << "[FAIL] JSONL line count"
            << std::endl;

        return 1;
    }

    if (
        lines[0].find(
            "\"timestamp_ns\":1000000001") ==
            std::string::npos ||
        lines[0].find(
            "\"sequence\":1") ==
            std::string::npos ||
        lines[0].find(
            "\"source\":\"imu\"") ==
            std::string::npos ||
        lines[0].find(
            "\"payload\":{\"valid\":true,\"roll\":0.1}") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] record preservation"
            << std::endl;

        return 1;
    }

    /*
     * Reopen logger and continue sequence from file.
     */
    TelemetryLogger reopened(config);

    TelemetryRecordInput arm;

    arm.timestamp_ns = 1000000004ULL;
    arm.source = "arm_state";
    arm.payload_json =
        "{\"valid\":true}";

    const auto r4 =
        reopened.write(arm);

    if (
        !r4.written ||
        r4.sequence != 4)
    {
        std::cerr
            << "[FAIL] sequence recovery"
            << std::endl;

        return 1;
    }

    if (
        readLines(path).size() != 4)
    {
        std::cerr
            << "[FAIL] append behavior"
            << std::endl;

        return 1;
    }

    /*
     * Deterministic rotation.
     */
    const auto rotation_path =
        root /
        "rotation.jsonl";

    TelemetryLoggerConfig rotation_config;

    rotation_config.path =
        rotation_path;

    rotation_config.max_file_bytes =
        180;

    TelemetryLogger rotating(
        rotation_config);

    TelemetryRecordInput large;

    large.timestamp_ns =
        2000000001ULL;

    large.source =
        "mode_status";

    large.payload_json =
        "{\"state\":\"OK\",\"padding\":\"123456789012345678901234567890\"}";

    const auto a =
        rotating.write(large);

    large.timestamp_ns =
        2000000002ULL;

    const auto b =
        rotating.write(large);

    if (
        !a.written ||
        !b.written)
    {
        std::cerr
            << "[FAIL] rotation writes"
            << std::endl;

        return 1;
    }

    const auto rotated_path =
        std::filesystem::path(
            rotation_path.string() +
            ".1");

    if (
        !std::filesystem::exists(
            rotation_path) ||
        !std::filesystem::exists(
            rotated_path))
    {
        std::cerr
            << "[FAIL] deterministic rotation"
            << std::endl;

        return 1;
    }

    /*
     * Individual record larger than configured file.
     */
    TelemetryLoggerConfig tiny_config;

    tiny_config.path =
        root /
        "tiny.jsonl";

    tiny_config.max_file_bytes = 32;

    TelemetryLogger tiny(
        tiny_config);

    if (
        tiny.write(imu).status !=
        TelemetryWriteStatus::
            RECORD_TOO_LARGE)
    {
        std::cerr
            << "[FAIL] file size guard"
            << std::endl;

        return 1;
    }

    /*
     * Known unwritable virtual filesystem path.
     */
    TelemetryLoggerConfig bad_path_config;

    bad_path_config.path =
        "/proc/booster_t2_section30/telemetry.jsonl";

    TelemetryLogger bad_path_logger(
        bad_path_config);

    const auto bad_path_result =
        bad_path_logger.write(imu);

    if (
        bad_path_result.written ||
        (
            bad_path_result.status !=
                TelemetryWriteStatus::
                    DIRECTORY_ERROR &&
            bad_path_result.status !=
                TelemetryWriteStatus::
                    OPEN_ERROR))
    {
        std::cerr
            << "[FAIL] file-open failure handling"
            << std::endl;

        return 1;
    }

    TelemetryFormatter formatter;

    std::cout
        << formatter.resultToJson(r4)
        << std::endl;

    std::cout
        << "[PASS] telemetry record model"
        << std::endl;

    std::cout
        << "[PASS] timestamp validation"
        << std::endl;

    std::cout
        << "[PASS] empty source rejection"
        << std::endl;

    std::cout
        << "[PASS] source-name validation"
        << std::endl;

    std::cout
        << "[PASS] malformed payload rejection"
        << std::endl;

    std::cout
        << "[PASS] monotonic sequence numbering"
        << std::endl;

    std::cout
        << "[PASS] timestamp/source/payload preservation"
        << std::endl;

    std::cout
        << "[PASS] JSON Lines append"
        << std::endl;

    std::cout
        << "[PASS] multiple source schemas"
        << std::endl;

    std::cout
        << "[PASS] sequence recovery across reopen"
        << std::endl;

    std::cout
        << "[PASS] deterministic .1 rotation"
        << std::endl;

    std::cout
        << "[PASS] file-size guard"
        << std::endl;

    std::cout
        << "[PASS] file-open failure handling"
        << std::endl;

    std::cout
        << "[PASS] Section 30"
        << std::endl;

    std::filesystem::remove_all(
        root,
        ec);

    return 0;
}
