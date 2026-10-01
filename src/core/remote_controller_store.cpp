#include "booster_t2/remote_controller_store.hpp"

namespace booster_t2 {

void RemoteControllerStore::update(
    const RemoteControllerSample& sample)
{
    std::lock_guard<std::mutex> lock(mutex_);
    sample_ = sample;
}

RemoteControllerSample
RemoteControllerStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);
    return sample_;
}

void RemoteControllerStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);
    sample_ = RemoteControllerSample{};
}

}  // namespace booster_t2
