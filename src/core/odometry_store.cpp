#include "booster_t2/odometry_store.hpp"

namespace booster_t2 {

void OdometryStore::update(
    const OdometrySample& sample)
{
    std::lock_guard<std::mutex> lock(mutex_);

    sample_ = sample;
}

OdometrySample OdometryStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return sample_;
}

void OdometryStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    sample_ =
        OdometrySample{};
}

}  // namespace booster_t2
