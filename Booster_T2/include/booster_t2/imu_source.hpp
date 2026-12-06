#pragma once

#include "booster_t2/imu_state.hpp"

namespace booster_t2 {

class ImuSource
{
public:
    virtual ~ImuSource() = default;

    virtual ImuSample read() = 0;

    virtual const char* backendName() const = 0;
};

}  // namespace booster_t2
