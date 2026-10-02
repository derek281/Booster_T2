#pragma once

#include <mutex>

#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

class OmniMotionStore
{
public:
    void update(
        const OmniMotionResult& result);

    OmniMotionResult snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    OmniMotionResult result_;
};

}  // namespace booster_t2
