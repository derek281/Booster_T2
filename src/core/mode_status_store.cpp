#include "booster_t2/mode_status_store.hpp"

namespace booster_t2 {

void ModeStatusStore::update(
    const RobotModeStatus& status)
{
    std::lock_guard<std::mutex> lock(mutex_);

    status_ = status;
}

RobotModeStatus ModeStatusStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return status_;
}

void ModeStatusStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    status_ =
        RobotModeStatus{};
}

}  // namespace booster_t2
