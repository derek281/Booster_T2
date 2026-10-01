#include "booster_t2/mock_odometry_source.hpp"

namespace booster_t2 {

OdometrySample MockOdometrySource::read()
{
    OdometrySample sample;

    sample.x = 1.25;

    sample.y = -0.50;

    sample.theta = 0.35;

    sample.valid = true;

    sample.connected = true;

    sample.timestamp_ns =
        1000000000ULL;

    sample.sequence = 1;

    sample.source =
        backendName();

    sample.message =
        "Synthetic odometry sample for offline testing";

    return sample;
}

const char*
MockOdometrySource::backendName() const
{
    return "MockOdometrySource";
}

}  // namespace booster_t2
