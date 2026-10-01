#include "booster_t2/identity_store.hpp"

namespace booster_t2 {

void IdentityStore::clear()
{
    std::lock_guard<std::mutex> lock(mutex_);

    identity_ =
        RobotIdentity{};
}

void IdentityStore::update(
    const RobotIdentity& identity)
{
    std::lock_guard<std::mutex> lock(mutex_);

    identity_ =
        identity;
}

RobotIdentity IdentityStore::snapshot() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return identity_;
}

bool IdentityStore::valid() const
{
    std::lock_guard<std::mutex> lock(mutex_);

    return identity_.valid;
}

}  // namespace booster_t2
