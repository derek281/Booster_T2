#pragma once

#include <mutex>

#include "booster_t2/turning_motion.hpp"

namespace booster_t2 {

class TurningMotionStore
{
public:
    void update(
        const TurningMotionResult& result);

    TurningMotionResult snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    TurningMotionResult result_;
};

}  // namespace booster_t2
