#include "booster_t2/head_control_store.hpp"

namespace booster_t2 {

void HeadControlStore::update(
    const HeadCommandResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

HeadCommandResult
HeadControlStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

void HeadControlStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = HeadCommandResult{};
}

}  // namespace booster_t2
