#include <cstdint>
#include <iostream>
#include <string>

#include "booster_t2/telemetry_formatter.hpp"
#include "booster_t2/telemetry_logger.hpp"

int main(
    int argc,
    char** argv)
{
    using namespace booster_t2;

    const std::string path =
        argc >= 2
            ? argv[1]
            : "logs/telemetry/telemetry.jsonl";

    TelemetryLoggerConfig config;

    config.path = path;

    TelemetryLogger logger(config);
    TelemetryFormatter formatter;

    const TelemetryRecordInput records[] =
    {
        {
            1000000001ULL,
            "imu",
            "{\"valid\":true,\"roll\":0.01,\"pitch\":-0.02}"
        },
        {
            1000000002ULL,
            "odometry",
            "{\"x\":1.0,\"y\":2.0,\"yaw\":0.1}"
        },
        {
            1000000003ULL,
            "gamepad_teleop",
            "{\"motion_authorized\":false,\"stop_required\":true}"
        },
        {
            1000000004ULL,
            "locomotion_supervisor",
            "{\"status\":\"BLOCKED_DEADMAN_RELEASED\",\"authorized\":false}"
        }
    };

    int failures = 0;

    for (const auto& record : records)
    {
        const auto result =
            logger.write(record);

        std::cout
            << formatter.resultToJson(
                   result)
            << std::endl;

        if (!result.written)
        {
            ++failures;
        }
    }

    if (failures != 0)
    {
        std::cout
            << "[FAIL] synthetic telemetry logging"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] synthetic telemetry logging"
        << std::endl;

    std::cout
        << "robot_commands_sent=0"
        << std::endl;

    return 0;
}
