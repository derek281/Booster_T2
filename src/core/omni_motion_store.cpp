#include "booster_t2/omni_motion_store.hpp"

namespace booster_t2 {

void OmniMotionStore::update(
    const OmniMotionResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

OmniMotionResult
OmniMotionStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

void OmniMotionStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = OmniMotionResult{};
}

}  // namespace booster_t2
