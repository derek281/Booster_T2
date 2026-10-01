#include "booster_t2/imu_store.hpp"

namespace booster_t2 {

void ImuStore::update(
    const ImuSample& sample)
{
    std::lock_guard<std::mutex> lock(mutex_);

    sample_ = sample;
}

ImuSample ImuStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return sample_;
}

void ImuStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    sample_ = ImuSample{};
}

}  // namespace booster_t2
