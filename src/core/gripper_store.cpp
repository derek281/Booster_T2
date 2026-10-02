#include "booster_t2/gripper_store.hpp"

namespace booster_t2 {

void
GripperStore::update(
    const GripperResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

GripperResult
GripperStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

}  // namespace booster_t2
