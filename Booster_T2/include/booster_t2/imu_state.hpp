#pragma once

#include <array>
#include <cstdint>
#include <string>

namespace booster_t2 {

enum class ImuHealth
{
    UNKNOWN = 0,
    OK,
    STALE,
    DISCONNECTED,
    INVALID,
    ERROR
};

const char* imuHealthToString(
    ImuHealth health);

struct ImuSample
{
    std::array<double, 3> rpy{
        0.0, 0.0, 0.0};

    std::array<double, 3> gyro{
        0.0, 0.0, 0.0};

    std::array<double, 3> acc{
        0.0, 0.0, 0.0};

    bool valid = false;

    bool connected = false;

    uint64_t timestamp_ns = 0;

    uint64_t sequence = 0;

    std::string source;

    std::string message;
};

struct ImuStatus
{
    ImuHealth health =
        ImuHealth::UNKNOWN;

    uint64_t now_ns = 0;

    uint64_t timestamp_ns = 0;

    uint64_t age_ns = 0;

    uint64_t stale_threshold_ns =
        1000000000ULL;

    bool connected = false;

    bool valid = false;
};

struct ImuValidationResult
{
    bool finite = false;

    bool rpy_plausible = false;

    bool gyro_plausible = false;

    bool acceleration_plausible = false;

    bool overall_valid = false;

    double gyro_norm = 0.0;

    double acceleration_norm = 0.0;

    std::string message;
};

}  // namespace booster_t2
