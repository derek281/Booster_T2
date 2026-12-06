#include "booster_t2/booster_discovery.hpp"

#include <booster/robot/channel/channel_factory.hpp>

namespace booster_t2 {

DiscoveryResult BoosterDiscovery::discover(
    const DiscoveryOptions& options)
{
    DiscoveryResult result;

    result.backend =
        backendName();

    result.started_at_ns = 0;

    /*
     * HARDWARE GATE
     *
     * The real T2 is not currently available.
     *
     * Therefore this class MUST NOT initialize DDS yet.
     */

    if (!options.enable_hardware)
    {
        result.status =
            DiscoveryStatus::HARDWARE_PENDING;

        result.message =
            "Real Booster T2 discovery disabled";

        return result;
    }

    /*
     * FUTURE REAL HARDWARE IMPLEMENTATION
     *
     * PENDING:
     *
     * booster::robot::ChannelFactory::Instance()->Init(
     *     options.domain_id,
     *     options.network_interface);
     *
     * After that:
     *
     * 1. initialize read-only discovery/client services
     * 2. query actual robot/device information
     * 3. verify model == T2
     * 4. fill only fields actually provided by the SDK
     * 5. do NOT invent unavailable serial/version/address fields
     *
     * IMPORTANT:
     *
     * No locomotion commands
     * No arm commands
     * No LowCmd publisher
     */

    result.status =
        DiscoveryStatus::HARDWARE_PENDING;

    result.message =
        "Physical Booster T2 required for DDS discovery";

    return result;
}

const char* BoosterDiscovery::backendName() const
{
    return "BoosterDiscovery";
}

}  // namespace booster_t2
