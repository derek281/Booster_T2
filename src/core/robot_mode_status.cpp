#include "booster_t2/robot_mode_status.hpp"

namespace booster_t2 {

const char* modeStatusQueryStateToString(
    ModeStatusQueryState state)
{
    switch (state)
    {
        case ModeStatusQueryState::UNKNOWN:
            return "UNKNOWN";

        case ModeStatusQueryState::OK:
            return "OK";

        case ModeStatusQueryState::NOT_CONNECTED:
            return "NOT_CONNECTED";

        case ModeStatusQueryState::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case ModeStatusQueryState::TIMEOUT:
            return "TIMEOUT";

        case ModeStatusQueryState::ERROR:
            return "ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
