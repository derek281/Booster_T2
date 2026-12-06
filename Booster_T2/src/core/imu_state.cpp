#include "booster_t2/imu_state.hpp"

namespace booster_t2 {

const char* imuHealthToString(
    ImuHealth health)
{
    switch (health)
    {
        case ImuHealth::UNKNOWN:
            return "UNKNOWN";

        case ImuHealth::OK:
            return "OK";

        case ImuHealth::STALE:
            return "STALE";

        case ImuHealth::DISCONNECTED:
            return "DISCONNECTED";

        case ImuHealth::INVALID:
            return "INVALID";

        case ImuHealth::ERROR:
            return "ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
