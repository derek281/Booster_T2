#include "booster_t2/mock_mode_status_provider.hpp"

namespace booster_t2 {

RobotModeStatus MockModeStatusProvider::query()
{
    RobotModeStatus result;

    result.query_state =
        ModeStatusQueryState::OK;

    /*
     * Mock values are synthetic application-test values.
     *
     * They must not be treated as measured physical T2 state.
     */

    result.current_mode = 2;

    result.current_body_control = 0;

    result.current_actions =
    {
        0
    };

    result.mode_valid = true;

    result.status_valid = true;

    result.connected = true;

    result.timestamp_ns =
        1000000000ULL;

    result.source =
        backendName();

    result.message =
        "Mock robot mode/status";

    return result;
}

const char* MockModeStatusProvider::backendName() const
{
    return "MockModeStatusProvider";
}

}  // namespace booster_t2
