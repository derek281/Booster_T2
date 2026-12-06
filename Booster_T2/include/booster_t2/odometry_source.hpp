#pragma once

#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

class OdometrySource
{
public:
    virtual ~OdometrySource() = default;

    virtual OdometrySample read() = 0;

    virtual const char* backendName() const = 0;
};

}  // namespace booster_t2
