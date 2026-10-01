#pragma once

#include <array>
#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2 {

enum class LowLevelStateHealth
{
    UNKNOWN = 0,
    OK,
    STALE,
    DISCONNECTED,
    ERROR
};

const char* lowLevelStateHealthToString(
    LowLevelStateHealth health);

struct LowLevelImuSample
{
    std::array<double, 3> rpy{
        0.0, 0.0, 0.0};

    std::array<double, 3> gyro{
        0.0, 0.0, 0.0};

    std::array<double, 3> acc{
        0.0, 0.0, 0.0};

    bool valid = false;
};

struct LowLevelMotorSample
{
    /*
     * Only fields verified in the installed SDK example
     * are represented here.
     */

    double dq = 0.0;

    double ddq = 0.0;

    double tau_est = 0.0;

    bool valid = false;
};

struct LowLevelStateSnapshot
{
    LowLevelImuSample imu;

    std::vector<LowLevelMotorSample>
        serial_motors;

    std::vector<LowLevelMotorSample>
        parallel_motors;

    bool valid = false;

    bool connected = false;

    uint64_t timestamp_ns = 0;

    uint64_t sequence = 0;

    std::string source;

    std::string message;
};

struct LowLevelStateStatus
{
    LowLevelStateHealth health =
        LowLevelStateHealth::UNKNOWN;

    uint64_t now_ns = 0;

    uint64_t state_timestamp_ns = 0;

    uint64_t age_ns = 0;

    uint64_t stale_threshold_ns =
        1000000000ULL;

    bool connected = false;

    bool valid = false;
};

}  // namespace booster_t2
