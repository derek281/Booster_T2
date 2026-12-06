#pragma once

#include <mutex>

#include "booster_t2/arm_state.hpp"

namespace booster_t2 {

class ArmStateStore
{
public:
    void update(
        const ArmState& state);

    ArmState snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    ArmState state_;
};

}  // namespace booster_t2
