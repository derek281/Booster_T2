#include "booster_t2/builtin_action_store.hpp"

namespace booster_t2 {

void BuiltinActionStore::update(
    const BuiltinActionResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

BuiltinActionResult
BuiltinActionStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

}  // namespace booster_t2
