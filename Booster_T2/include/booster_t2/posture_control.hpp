#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class PostureCommand
{
    NONE = 0,
    ENTER_PREPARE,
    GET_UP
};

enum class PostureCommandStatus
{
    UNKNOWN = 0,
    READY,
    BLOCKED,
    SUCCESS,
    SERVICE_UNAVAILABLE,
    RPC_ERROR,
    HARDWARE_UNAVAILABLE
};

const char* postureCommandToString(
    PostureCommand command);

const char* postureCommandStatusToString(
    PostureCommandStatus status);

struct PostureCommandRequest
{
    PostureCommand command =
        PostureCommand::NONE;

    bool enable_hardware = false;

    bool enable_commands = false;

    bool explicit_execute = false;
};

struct PostureCommandResult
{
    PostureCommand command =
        PostureCommand::NONE;

    PostureCommandStatus status =
        PostureCommandStatus::UNKNOWN;

    bool command_authorized = false;

    bool command_sent = false;

    int32_t rpc_code = -1;

    int mode_before = -1;

    int mode_after = -1;

    int body_control_before = -1;

    int body_control_after = -1;

    std::string backend;

    std::string message;
};

}  // namespace booster_t2
