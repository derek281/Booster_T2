#include "booster_t2/mock_discovery.hpp"

namespace booster_t2 {

DiscoveryResult MockDiscovery::discover(
    const DiscoveryOptions& options)
{
    DiscoveryResult result;

    result.backend =
        backendName();

    result.started_at_ns =
        1000000000ULL;

    if (options.timeout_ms == 0)
    {
        result.status =
            DiscoveryStatus::TIMEOUT;

        result.message =
            "Mock discovery timeout";

        result.finished_at_ns =
            result.started_at_ns;

        result.duration_ns = 0;

        return result;
    }

    result.robot.robot_name =
        options.robot_name.empty()
            ? "mock_booster_t2"
            : options.robot_name;

    result.robot.model =
        "T2";

    result.robot.serial_number =
        "MOCK-T2-0001";

    result.robot.software_version =
        "mock";

    result.robot.sdk_compatible_version =
        "1.7.3";

    result.robot.network_interface =
        options.network_interface.empty()
            ? "mock0"
            : options.network_interface;

    result.robot.robot_address =
        "mock://booster-t2";

    result.robot.domain_id =
        options.domain_id;

    result.robot.valid =
        true;

    result.status =
        DiscoveryStatus::FOUND;

    result.message =
        "Mock Booster T2 discovered";

    result.finished_at_ns =
        1200000000ULL;

    result.duration_ns =
        result.finished_at_ns -
        result.started_at_ns;

    return result;
}

const char* MockDiscovery::backendName() const
{
    return "MockDiscovery";
}

}  // namespace booster_t2
