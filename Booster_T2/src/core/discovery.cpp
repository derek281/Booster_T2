#include "booster_t2/discovery.hpp"

namespace booster_t2 {

const char* discoveryStatusToString(
    DiscoveryStatus status)
{
    switch (status)
    {
        case DiscoveryStatus::UNKNOWN:
            return "UNKNOWN";

        case DiscoveryStatus::FOUND:
            return "FOUND";

        case DiscoveryStatus::NOT_FOUND:
            return "NOT_FOUND";

        case DiscoveryStatus::TIMEOUT:
            return "TIMEOUT";

        case DiscoveryStatus::HARDWARE_PENDING:
            return "HARDWARE_PENDING";

        case DiscoveryStatus::CONFIG_ERROR:
            return "CONFIG_ERROR";

        case DiscoveryStatus::ERROR:
            return "ERROR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
