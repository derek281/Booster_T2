#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class GripperSide
{
    LEFT = 0,
    RIGHT = 1
};

enum class GripperMode
{
    POSITION = 0,
    FORCE = 1
};

enum class GripperStatus
{
    UNKNOWN = 0,
    READY,
    BLOCKED,
    SUCCESS,
    INVALID_PARAMETER,
    SERVICE_UNAVAILABLE,
    HARDWARE_UNAVAILABLE,
    DAMPING_MODE,
    RPC_ERROR
};

struct GripperCommand
{
    GripperSide side = GripperSide::RIGHT;
    GripperMode mode = GripperMode::POSITION;

    int32_t position = 500;
    int32_t force = 200;
    int32_t speed = 200;
};

struct GripperRequest
{
    GripperCommand command;

    bool hardware_enabled = false;
    bool commands_enabled = false;
    bool explicit_execute = false;

    bool service_available = false;
    bool hand_catalog_available = false;
    bool compatible_gripper_confirmed = false;
    bool mode_query_valid = false;
    bool damping_mode = true;
};

struct GripperResult
{
    GripperStatus status = GripperStatus::UNKNOWN;

    bool authorized = false;
    bool sent = false;

    int32_t rpc_code = 0;

    GripperCommand command;

    std::string backend;
    std::string reason;
};

const char* gripperSideToString(
    GripperSide side);

const char* gripperModeToString(
    GripperMode mode);

const char* gripperStatusToString(
    GripperStatus status);

}  // namespace booster_t2
