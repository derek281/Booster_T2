#include "booster_t2/odometry_service.hpp"

#include "booster_t2/mock_odometry_source.hpp"

namespace booster_t2 {

std::unique_ptr<OdometrySource>
OdometryService::createSource(
    StartupProfile profile) const
{
    if (
        profile ==
        StartupProfile::MOCK)
    {
        return std::make_unique<
            MockOdometrySource>();
    }

    return nullptr;
}

OdometrySample
OdometryService::read(
    StartupProfile profile) const
{
    auto source =
        createSource(profile);

    if (source)
    {
        return source->read();
    }

    OdometrySample sample;

    sample.valid = false;

    sample.connected = false;

    if (
        profile ==
        StartupProfile::REAL_READONLY)
    {
        sample.source =
            "RealOdometer";

        sample.message =
            "Use booster_real_odometry_probe with physical T2";

        return sample;
    }

    sample.source =
        "OdometryService";

    sample.message =
        "Odometry unavailable for this profile";

    return sample;
}

}  // namespace booster_t2
