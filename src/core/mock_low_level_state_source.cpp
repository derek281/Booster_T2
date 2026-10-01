#include "booster_t2/mock_low_level_state_source.hpp"

namespace booster_t2 {

LowLevelStateSnapshot
MockLowLevelStateSource::read()
{
    LowLevelStateSnapshot state;

    state.connected = true;

    state.valid = true;

    state.timestamp_ns =
        1000000000ULL;

    state.sequence = 1;

    state.source =
        backendName();

    state.message =
        "Synthetic LowState for offline testing";

    state.imu.valid = true;

    state.imu.rpy =
    {
        0.01,
        -0.02,
        0.03
    };

    state.imu.gyro =
    {
        0.10,
        0.20,
        0.30
    };

    state.imu.acc =
    {
        0.0,
        0.0,
        9.81
    };

    /*
     * Synthetic counts only.
     *
     * These are NOT claims about actual Booster T2
     * serial/parallel motor counts.
     */

    state.serial_motors =
    {
        {0.10, 0.01, 1.1, true},
        {0.20, 0.02, 1.2, true},
        {0.30, 0.03, 1.3, true}
    };

    state.parallel_motors =
    {
        {0.40, 0.04, 2.1, true},
        {0.50, 0.05, 2.2, true}
    };

    return state;
}

const char*
MockLowLevelStateSource::backendName() const
{
    return "MockLowLevelStateSource";
}

}  // namespace booster_t2
