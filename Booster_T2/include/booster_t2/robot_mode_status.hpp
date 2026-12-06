#pragma once

#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2 {

enum class ModeStatusQueryState
{
    UNKNOWN = 0,
    OK,
    NOT_CONNECTED,
    SERVICE_UNAVAILABLE,
    TIMEOUT,
    ERROR
};

const char* modeStatusQueryStateToString(
    ModeStatusQueryState state);

struct RobotModeStatus
{
    ModeStatusQueryState query_state =
        ModeStatusQueryState::UNKNOWN;

    /*
     * Raw SDK numeric values.
     *
     * We intentionally preserve the raw values so the application
     * does not lose information if Booster adds enum values later.
     */

    int current_mode = -1;

    int current_body_control = -1;

    std::vector<int> current_actions;

    bool mode_valid = false;

    bool status_valid = false;

    bool connected = false;

    uint64_t timestamp_ns = 0;

    std::string source;

    std::string message;
};

}  // namespace booster_t2
