#include "booster_t2/mock_remote_controller_source.hpp"

namespace booster_t2 {

RemoteControllerSample
MockRemoteControllerSource::read()
{
    RemoteControllerSample sample;

    sample.event = 0x600;

    sample.lx = 0.25F;
    sample.ly = -0.50F;
    sample.rx = -0.20F;
    sample.ry = 0.10F;

    sample.a = true;

    sample.connected = true;
    sample.valid = true;

    sample.timestamp_ns =
        1000000000ULL;

    sample.sequence = 1;

    sample.source =
        backendName();

    sample.message =
        "Synthetic remote-controller state";

    return sample;
}

const char*
MockRemoteControllerSource::backendName() const
{
    return "MockRemoteControllerSource";
}

}  // namespace booster_t2
