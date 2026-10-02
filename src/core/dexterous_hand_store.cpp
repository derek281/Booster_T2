#include "booster_t2/dexterous_hand_store.hpp"

namespace booster_t2 {

void
DexterousHandStore::update(
    const DexterousResult& result)
{
    std::lock_guard<std::mutex> lock(mutex_);

    result_ = result;
}

DexterousResult
DexterousHandStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return result_;
}

}  // namespace booster_t2
