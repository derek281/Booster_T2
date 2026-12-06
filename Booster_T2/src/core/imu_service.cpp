#include "booster_t2/imu_service.hpp"

#include "booster_t2/mock_imu_source.hpp"

namespace booster_t2 {

std::unique_ptr<ImuSource>
ImuService::createSource(
    StartupProfile profile) const
{
    if (
        profile ==
        StartupProfile::MOCK)
    {
        return std::make_unique<
            MockImuSource>();
    }

    return nullptr;
}

ImuSample ImuService::read(
    StartupProfile profile) const
{
    auto source =
        createSource(profile);

    if (source)
    {
        return source->read();
    }

    ImuSample sample;

    sample.valid = false;

    sample.connected = false;

    if (
        profile ==
        StartupProfile::REAL_READONLY)
    {
        sample.source =
            "RealLowStateImu";

        sample.message =
            "Use booster_real_imu_probe with physical T2";

        return sample;
    }

    sample.source =
        "ImuService";

    sample.message =
        "IMU unavailable for this profile";

    return sample;
}

}  // namespace booster_t2
