#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

const char* odometryHealthToString(
    OdometryHealth health)
{
    switch (health)
    {
        case OdometryHealth::UNKNOWN:
            return "UNKNOWN";

        case OdometryHealth::OK:
            return "OK";

        case OdometryHealth::STALE:
            return "STALE";

        case OdometryHealth::DISCONNECTED:
            return "DISCONNECTED";

        case OdometryHealth::INVALID:
            return "INVALID";

        case OdometryHealth::ERROR:
            return "ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
