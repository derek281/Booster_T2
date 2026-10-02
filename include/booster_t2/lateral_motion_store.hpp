#pragma once

#include <mutex>

#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

class LateralMotionStore
{
public:
    void update(
        const LateralMotionResult& result);

    LateralMotionResult snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    LateralMotionResult result_;
};

}  // namespace booster_t2
