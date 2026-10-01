#pragma once

#include <mutex>

#include "booster_t2/low_level_state.hpp"

namespace booster_t2 {

class LowLevelStateStore
{
public:
    void update(
        const LowLevelStateSnapshot& state);

    LowLevelStateSnapshot snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    LowLevelStateSnapshot state_;
};

}  // namespace booster_t2
