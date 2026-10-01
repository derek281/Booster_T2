#pragma once

#include "booster_t2/imu_source.hpp"

namespace booster_t2 {

class MockImuSource :
    public ImuSource
{
public:
    ImuSample read() override;

    const char* backendName() const override;
};

}  // namespace booster_t2
