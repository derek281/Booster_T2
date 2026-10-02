#pragma once

#include <cstdint>

namespace booster_t2 {

struct LocomotionWatchdogState
{
    bool command_active = false;

    uint64_t command_start_ms = 0;

    uint32_t timeout_ms = 0;
};

class LocomotionWatchdog
{
public:
    void arm(
        uint64_t now_ms,
        uint32_t timeout_ms);

    void clear();

    bool expired(
        uint64_t now_ms) const;

    const LocomotionWatchdogState& state() const;

private:
    LocomotionWatchdogState state_;
};

}  // namespace booster_t2
