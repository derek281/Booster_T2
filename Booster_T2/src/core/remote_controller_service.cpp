#include "booster_t2/remote_controller_service.hpp"

#include "booster_t2/mock_remote_controller_source.hpp"

namespace booster_t2 {

std::unique_ptr<RemoteControllerSource>
RemoteControllerService::createSource(
    StartupProfile profile) const
{
    if (profile == StartupProfile::MOCK)
    {
        return std::make_unique<
            MockRemoteControllerSource>();
    }

    return nullptr;
}

RemoteControllerSample
RemoteControllerService::read(
    StartupProfile profile) const
{
    auto source =
        createSource(profile);

    if (source)
    {
        return source->read();
    }

    RemoteControllerSample sample;

    sample.connected = false;
    sample.valid = false;

    if (profile == StartupProfile::REAL_READONLY)
    {
        sample.source =
            "RealRemoteController";

        sample.message =
            "Use booster_real_remote_controller_probe";

        return sample;
    }

    sample.source =
        "RemoteControllerService";

    sample.message =
        "Remote-controller state unavailable";

    return sample;
}

}  // namespace booster_t2
