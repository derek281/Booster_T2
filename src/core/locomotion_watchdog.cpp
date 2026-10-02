#include "booster_t2/locomotion_watchdog.hpp"

namespace booster_t2 {

void LocomotionWatchdog::arm(
    uint64_t now_ms,
    uint32_t timeout_ms)
{
    state_.command_active = true;
    state_.command_start_ms = now_ms;
    state_.timeout_ms = timeout_ms;
}

void LocomotionWatchdog::clear()
{
    state_ = LocomotionWatchdogState{};
}

bool LocomotionWatchdog::expired(
    uint64_t now_ms) const
{
    if (!state_.command_active)
    {
        return false;
    }

    if (now_ms < state_.command_start_ms)
    {
        return true;
    }

    return
        now_ms - state_.command_start_ms >=
        state_.timeout_ms;
}

const LocomotionWatchdogState&
LocomotionWatchdog::state() const
{
    return state_;
}

}  // namespace booster_t2
