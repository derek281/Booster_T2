#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class HeadCommandType
{
    NONE = 0,
    POSITION,
    POSITION_WITH_TIME,
    DIRECTION
};

enum class HeadCommandStatus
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

const char* headCommandTypeToString(
    HeadCommandType type);

const char* headCommandStatusToString(
    HeadCommandStatus status);

struct HeadCommandRequest
{
    HeadCommandType type =
        HeadCommandType::NONE;

    /*
     * Absolute target arguments passed directly to
     * B1LocoClient::RotateHead / RotateHeadWithTime.
     *
     * Unit: rad.
     *
     * The local SDK inspection does not provide the
     * physical T2 joint ranges here.
     */
    float pitch_rad = 0.0F;
    float yaw_rad = 0.0F;

    /*
     * Used by RotateHeadWithTime.
     */
    int time_millis = 0;

    /*
     * Used by RotateHeadWithDirection.
     * Exact SDK contract: -1, 0, or +1.
     */
    int pitch_direction = 0;
    int yaw_direction = 0;

    bool enable_hardware = false;
    bool enable_commands = false;
    bool explicit_execute = false;
};

struct HeadCommandResult
{
    HeadCommandType type =
        HeadCommandType::NONE;

    HeadCommandStatus status =
        HeadCommandStatus::UNKNOWN;

    bool command_authorized = false;
    bool command_sent = false;

    float requested_pitch_rad = 0.0F;
    float requested_yaw_rad = 0.0F;

    int requested_time_millis = 0;

    int requested_pitch_direction = 0;
    int requested_yaw_direction = 0;

    int32_t rpc_code = -1;

    std::string backend;
    std::string message;
};

}  // namespace booster_t2
