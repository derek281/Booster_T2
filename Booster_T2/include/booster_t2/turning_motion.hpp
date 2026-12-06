#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class TurningDirection
{
    STOP = 0,
    LEFT,
    RIGHT
};

enum class TurningMotionStatus
{
    UNKNOWN = 0,
    BLOCKED,
    SUCCESS,
    INVALID_REQUEST,
    SERVICE_UNAVAILABLE,
    RPC_ERROR,
    HARDWARE_UNAVAILABLE
};

const char* turningDirectionToString(
    TurningDirection direction);

const char* turningMotionStatusToString(
    TurningMotionStatus status);

struct TurningMotionRequest
{
    TurningDirection direction =
        TurningDirection::STOP;

    float yaw_rate_rad_s = 0.0F;

    uint32_t duration_ms = 0;

    bool enable_hardware = false;
    bool enable_commands = false;
    bool explicit_execute = false;
};

struct TurningMotionResult
{
    TurningDirection direction =
        TurningDirection::STOP;

    TurningMotionStatus status =
        TurningMotionStatus::UNKNOWN;

    bool command_authorized = false;
    bool command_sent = false;
    bool stop_sent = false;

    float requested_yaw_rate_rad_s = 0.0F;
    float commanded_vyaw_rad_s = 0.0F;

    uint32_t duration_ms = 0;

    int32_t walking_mode_rpc_code = -1;
    int32_t move_rpc_code = -1;
    int32_t stop_rpc_code = -1;
    int32_t prepare_mode_rpc_code = -1;

    std::string backend;
    std::string message;
};

}  // namespace booster_t2
