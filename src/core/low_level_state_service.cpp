#include "booster_t2/low_level_state_service.hpp"

#include "booster_t2/mock_low_level_state_source.hpp"

namespace booster_t2 {

std::unique_ptr<LowLevelStateSource>
LowLevelStateService::createSource(
    StartupProfile profile) const
{
    if (
        profile ==
        StartupProfile::MOCK)
    {
        return std::make_unique<
            MockLowLevelStateSource>();
    }

    return nullptr;
}

LowLevelStateSnapshot
LowLevelStateService::read(
    StartupProfile profile) const
{
    auto source =
        createSource(profile);

    if (source)
    {
        return source->read();
    }

    LowLevelStateSnapshot result;

    result.connected = false;

    result.valid = false;

    if (
        profile ==
        StartupProfile::REAL_READONLY)
    {
        result.source =
            "RealLowState";

        result.message =
            "Use booster_real_low_state_probe with physical T2";

        return result;
    }

    result.source =
        "LowLevelStateService";

    result.message =
        "Low-level state not available for this profile";

    return result;
}

}  // namespace booster_t2
