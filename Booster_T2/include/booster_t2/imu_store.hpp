#pragma once

#include <mutex>

#include "booster_t2/imu_state.hpp"

namespace booster_t2 {

class ImuStore
{
public:
    void update(
        const ImuSample& sample);

    ImuSample snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    ImuSample sample_;
};

}  // namespace booster_t2
