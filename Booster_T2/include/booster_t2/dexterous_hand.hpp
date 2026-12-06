#pragma once

#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2 {

enum class DexterousSide
{
    LEFT = 0,
    RIGHT = 1
};

enum class DexterousHandType
{
    INSPIRE = 0,
    INSPIRE_TOUCH = 2,
    REVO = 3,
    UNKNOWN = -1
};

enum class DexterousStatus
{
    UNKNOWN = 0,
    READY,
    BLOCKED,
    SUCCESS,
    INVALID_AXIS_COUNT,
    INVALID_SEQUENCE,
    INVALID_ANGLE,
    SERVICE_UNAVAILABLE,
    HARDWARE_UNAVAILABLE,
    HAND_TYPE_UNVERIFIED,
    DAMPING_MODE,
    RPC_ERROR
};

struct DexterousAxisCommand
{
    int32_t seq = 0;
    int32_t angle = 350;
    int32_t force = 400;
    int32_t speed = 800;
};

struct DexterousCommand
{
    DexterousSide side = DexterousSide::RIGHT;

    DexterousHandType hand_type =
        DexterousHandType::INSPIRE;

    std::vector<DexterousAxisCommand> axes;
};

struct DexterousRequest
{
    DexterousCommand command;

    bool hardware_enabled = false;
    bool commands_enabled = false;
    bool explicit_execute = false;

    bool service_available = false;

    bool hand_catalog_available = false;
    bool compatible_hand_confirmed = false;

    bool mode_query_valid = false;
    bool damping_mode = true;
};

struct DexterousResult
{
    DexterousStatus status =
        DexterousStatus::UNKNOWN;

    bool authorized = false;
    bool sent = false;

    int32_t rpc_code = 0;

    DexterousCommand command;

    std::string backend;
    std::string reason;
};

const char* dexterousSideToString(
    DexterousSide side);

const char* dexterousHandTypeToString(
    DexterousHandType type);

const char* dexterousStatusToString(
    DexterousStatus status);

DexterousCommand makeOfficialInspireGraspProfile(
    DexterousSide side);

}  // namespace booster_t2
