#include "booster_t2/mode_status_service.hpp"

#include "booster_t2/mock_mode_status_provider.hpp"

namespace booster_t2 {

std::unique_ptr<ModeStatusProvider>
ModeStatusService::createProvider(
    StartupProfile profile) const
{
    if (
        profile ==
        StartupProfile::MOCK)
    {
        return
            std::make_unique<
                MockModeStatusProvider>();
    }

    /*
     * Real hardware mode/status uses the dedicated
     * B1LocoClient probe built later in this section.
     *
     * It is intentionally not invoked automatically here.
     */

    return nullptr;
}

RobotModeStatus ModeStatusService::query(
    StartupProfile profile) const
{
    auto provider =
        createProvider(profile);

    if (provider)
    {
        return provider->query();
    }

    RobotModeStatus result;

    if (
        profile ==
        StartupProfile::REAL_READONLY)
    {
        result.query_state =
            ModeStatusQueryState::SERVICE_UNAVAILABLE;

        result.message =
            "Use booster_real_mode_status_probe with physical T2";

        result.source =
            "RealB1LocoClient";

        return result;
    }

    result.query_state =
        ModeStatusQueryState::ERROR;

    result.message =
        "Mode/status query not allowed for this profile";

    return result;
}

}  // namespace booster_t2
