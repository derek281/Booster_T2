#pragma once

#include <mutex>

#include "booster_t2/discovery.hpp"

namespace booster_t2 {

class IdentityStore
{
public:
    void clear();

    void update(
        const RobotIdentity& identity);

    RobotIdentity snapshot() const;

    bool valid() const;

private:
    mutable std::mutex mutex_;

    RobotIdentity identity_;
};

}  // namespace booster_t2
