#include "booster_t2/posture_store.hpp"

namespace booster_t2 {

void PostureStore::update(
    const PostureCommandResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);
    result_ = result;
}

PostureCommandResult
PostureStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);
    return result_;
}

void PostureStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);
    result_ = PostureCommandResult{};
}

}  // namespace booster_t2
