#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class OmniMotionStatus
{
    UNKNOWN = 0,
    BLOCKED,
    SUCCESS,
    INVALID_REQUEST,
    SERVICE_UNAVAILABLE,
    RPC_ERROR,
    HARDWARE_UNAVAILABLE
};

const char* omniMotionStatusToString(
    OmniMotionStatus status);

struct OmniMotionRequest
{
    float vx_mps = 0.0F;
    float vy_mps = 0.0F;
    float vyaw_rad_s = 0.0F;

    uint32_t duration_ms = 0;

    bool enable_hardware = false;
    bool enable_commands = false;
    bool explicit_execute = false;
};

struct OmniMotionResult
{
    OmniMotionStatus status =
        OmniMotionStatus::UNKNOWN;

    bool command_authorized = false;
    bool command_sent = false;
    bool stop_sent = false;

    float requested_vx_mps = 0.0F;
    float requested_vy_mps = 0.0F;
    float requested_vyaw_rad_s = 0.0F;

    float commanded_vx_mps = 0.0F;
    float commanded_vy_mps = 0.0F;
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
