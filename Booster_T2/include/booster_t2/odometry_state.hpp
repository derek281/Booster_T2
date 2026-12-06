#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class OdometryHealth
{
    UNKNOWN = 0,
    OK,
    STALE,
    DISCONNECTED,
    INVALID,
    ERROR
};

const char* odometryHealthToString(
    OdometryHealth health);

struct OdometrySample
{
    double x = 0.0;

    double y = 0.0;

    double theta = 0.0;

    bool valid = false;

    bool connected = false;

    uint64_t timestamp_ns = 0;

    uint64_t sequence = 0;

    std::string source;

    std::string message;
};

struct OdometryStatus
{
    OdometryHealth health =
        OdometryHealth::UNKNOWN;

    uint64_t now_ns = 0;

    uint64_t timestamp_ns = 0;

    uint64_t age_ns = 0;

    uint64_t stale_threshold_ns =
        1000000000ULL;

    bool connected = false;

    bool valid = false;
};

struct OdometryValidationResult
{
    bool finite = false;

    bool position_plausible = false;

    bool theta_plausible = false;

    bool overall_valid = false;

    std::string message;
};

struct OdometryDelta
{
    double dx = 0.0;

    double dy = 0.0;

    double dtheta = 0.0;

    double distance = 0.0;

    bool valid = false;

    bool jump_detected = false;
};

}  // namespace booster_t2
