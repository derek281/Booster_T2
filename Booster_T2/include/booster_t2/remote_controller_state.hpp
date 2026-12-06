#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class RemoteControllerHealth
{
    UNKNOWN = 0,
    OK,
    STALE,
    DISCONNECTED,
    INVALID,
    ERROR
};

const char* remoteControllerHealthToString(
    RemoteControllerHealth health);

const char* remoteControllerEventToString(
    uint32_t event);

struct RemoteControllerSample
{
    uint32_t event = 0;

    float lx = 0.0F;
    float ly = 0.0F;
    float rx = 0.0F;
    float ry = 0.0F;

    bool a = false;
    bool b = false;
    bool x = false;
    bool y = false;

    bool lb = false;
    bool rb = false;
    bool lt = false;
    bool rt = false;

    bool ls = false;
    bool rs = false;

    bool back = false;
    bool start = false;

    bool hat_c = false;
    bool hat_u = false;
    bool hat_d = false;
    bool hat_l = false;
    bool hat_r = false;

    bool hat_lu = false;
    bool hat_ld = false;
    bool hat_ru = false;
    bool hat_rd = false;

    uint8_t reserved = 0;

    bool connected = false;
    bool valid = false;

    uint64_t timestamp_ns = 0;
    uint64_t sequence = 0;

    std::string source;
    std::string message;
};

struct RemoteControllerStatus
{
    RemoteControllerHealth health =
        RemoteControllerHealth::UNKNOWN;

    uint64_t now_ns = 0;
    uint64_t timestamp_ns = 0;
    uint64_t age_ns = 0;

    uint64_t stale_threshold_ns =
        1000000000ULL;

    bool connected = false;
    bool valid = false;
};

struct RemoteControllerValidationResult
{
    bool finite = false;

    bool lx_in_range = false;
    bool ly_in_range = false;
    bool rx_in_range = false;
    bool ry_in_range = false;

    bool axes_in_range = false;

    bool overall_valid = false;

    std::string message;
};

}  // namespace booster_t2
