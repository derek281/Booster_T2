#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class LinearMotionDirection
{
    STOP = 0,
    FORWARD,
    BACKWARD
};

enum class LinearMotionStatus
{
    UNKNOWN = 0,
    READY,
    BLOCKED,
    SUCCESS,
    INVALID_REQUEST,
    SERVICE_UNAVAILABLE,
    RPC_ERROR,
    HARDWARE_UNAVAILABLE
};

const char* linearMotionDirectionToString(
    LinearMotionDirection direction);

const char* linearMotionStatusToString(
    LinearMotionStatus status);

struct LinearMotionRequest
{
    LinearMotionDirection direction =
        LinearMotionDirection::STOP;

    float speed_mps = 0.0F;

    uint32_t duration_ms = 0;

    bool enable_hardware = false;
    bool enable_commands = false;
    bool explicit_execute = false;
};

struct LinearMotionResult
{
    LinearMotionDirection direction =
        LinearMotionDirection::STOP;

    LinearMotionStatus status =
        LinearMotionStatus::UNKNOWN;

    bool command_authorized = false;
    bool command_sent = false;
    bool stop_sent = false;

    float requested_speed_mps = 0.0F;
    float commanded_vx_mps = 0.0F;

    uint32_t duration_ms = 0;

    int32_t walking_mode_rpc_code = -1;
    int32_t move_rpc_code = -1;
    int32_t stop_rpc_code = -1;

    std::string backend;
    std::string message;
};

}  // namespace booster_t2
