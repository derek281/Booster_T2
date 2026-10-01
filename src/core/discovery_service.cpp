#include "booster_t2/discovery_service.hpp"

#include "booster_t2/booster_discovery.hpp"
#include "booster_t2/mock_discovery.hpp"

namespace booster_t2 {

std::unique_ptr<DiscoveryInterface>
DiscoveryService::createBackend(
    StartupProfile profile) const
{
    if (
        profile ==
        StartupProfile::MOCK)
    {
        return
            std::make_unique<MockDiscovery>();
    }

    if (
        profile ==
        StartupProfile::REAL_READONLY)
    {
        return
            std::make_unique<BoosterDiscovery>();
    }

    /*
     * real-command discovery is intentionally rejected.
     *
     * Physical discovery must first be validated using
     * real-readonly.
     */

    return nullptr;
}

DiscoveryResult DiscoveryService::discover(
    StartupProfile profile,
    const DiscoveryOptions& options) const
{
    DiscoveryResult result;

    if (
        profile ==
        StartupProfile::REAL_COMMAND)
    {
        result.status =
            DiscoveryStatus::CONFIG_ERROR;

        result.message =
            "Robot discovery must use real-readonly before real-command";

        return result;
    }

    auto backend =
        createBackend(profile);

    if (!backend)
    {
        result.status =
            DiscoveryStatus::ERROR;

        result.message =
            "Unable to create discovery backend";

        return result;
    }

    return backend->discover(options);
}

}  // namespace booster_t2
