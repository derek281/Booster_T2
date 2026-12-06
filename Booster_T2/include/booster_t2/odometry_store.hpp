#pragma once

#include <mutex>

#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

class OdometryStore
{
public:
    void update(
        const OdometrySample& sample);

    OdometrySample snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    OdometrySample sample_;
};

}  // namespace booster_t2
