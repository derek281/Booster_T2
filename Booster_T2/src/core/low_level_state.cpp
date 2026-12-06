#include "booster_t2/low_level_state.hpp"

namespace booster_t2 {

const char* lowLevelStateHealthToString(
    LowLevelStateHealth health)
{
    switch (health)
    {
        case LowLevelStateHealth::UNKNOWN:
            return "UNKNOWN";

        case LowLevelStateHealth::OK:
            return "OK";

        case LowLevelStateHealth::STALE:
            return "STALE";

        case LowLevelStateHealth::DISCONNECTED:
            return "DISCONNECTED";

        case LowLevelStateHealth::ERROR:
            return "ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
