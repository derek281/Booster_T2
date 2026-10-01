#include "booster_t2/mock_imu_source.hpp"

namespace booster_t2 {

ImuSample MockImuSource::read()
{
    ImuSample sample;

    sample.connected = true;

    sample.valid = true;

    sample.timestamp_ns =
        1000000000ULL;

    sample.sequence = 1;

    sample.rpy =
    {
        0.01,
        -0.02,
        0.03
    };

    sample.gyro =
    {
        0.02,
        -0.01,
        0.03
    };

    sample.acc =
    {
        0.10,
        -0.20,
        9.79
    };

    sample.source =
        backendName();

    sample.message =
        "Synthetic IMU sample for offline testing";

    return sample;
}

const char*
MockImuSource::backendName() const
{
    return "MockImuSource";
}

}  // namespace booster_t2
