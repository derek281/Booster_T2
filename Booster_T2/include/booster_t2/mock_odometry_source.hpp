#pragma once

#include "booster_t2/odometry_source.hpp"

namespace booster_t2 {

class MockOdometrySource :
    public OdometrySource
{
public:
    OdometrySample read() override;

    const char* backendName() const override;
};

}  // namespace booster_t2
