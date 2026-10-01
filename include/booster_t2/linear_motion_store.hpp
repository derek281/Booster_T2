#pragma once

#include <mutex>

#include "booster_t2/linear_motion.hpp"

namespace booster_t2 {

class LinearMotionStore
{
public:
    void update(
        const LinearMotionResult& result);

    LinearMotionResult snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    LinearMotionResult result_;
};

}  // namespace booster_t2
