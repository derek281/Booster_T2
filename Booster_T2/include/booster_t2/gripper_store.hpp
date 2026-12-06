#pragma once

#include <mutex>

#include "booster_t2/gripper_control.hpp"

namespace booster_t2 {

class GripperStore
{
public:
    void update(
        const GripperResult& result);

    GripperResult snapshot() const;

private:
    mutable std::mutex mutex_;
    GripperResult result_;
};

}  // namespace booster_t2
