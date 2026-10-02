#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class BuiltinActionType
{
    NONE = 0,
    WAVE_HAND,
    HANDSHAKE,
    HAND_ON_CHEST_GREETING,
    BOW_AND_ARROW,
    CHARLESTON_DANCE
};

enum class BuiltinActionStatus
{
    UNKNOWN = 0,
    READY,
    BLOCKED,
    SUCCESS,
    SERVICE_UNAVAILABLE,
    RPC_ERROR,
    NOT_IMPLEMENTED
};

const char* builtinActionTypeToString(
    BuiltinActionType type);

const char* builtinActionStatusToString(
    BuiltinActionStatus status);

struct BuiltinActionRequest
{
    BuiltinActionType type =
        BuiltinActionType::NONE;

    bool enable_hardware = false;
    bool enable_commands = false;
    bool explicit_execute = false;
};

struct BuiltinActionResult
{
    BuiltinActionType type =
        BuiltinActionType::NONE;

    BuiltinActionStatus status =
        BuiltinActionStatus::UNKNOWN;

    bool authorized = false;
    bool sent = false;

    int32_t rpc_code = 0;

    std::string backend;
    std::string message;
};

}  // namespace booster_t2
