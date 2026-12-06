#include "booster_t2/arm_state_monitor.hpp"

namespace booster_t2 {

ArmStateMonitor::ArmStateMonitor(
    const ArmStateMonitorConfig& config)
    : config_(config)
{
}

ArmStateHealth
ArmStateMonitor::evaluate(
    bool connected,
    bool valid,
    uint64_t age_ns) const
{
    if (!connected)
    {
        return ArmStateHealth::DISCONNECTED;
    }

    if (!valid)
    {
        return ArmStateHealth::INVALID;
    }

    if (
        age_ns >
        config_.stale_after_ns)
    {
        return ArmStateHealth::STALE;
    }

    return ArmStateHealth::OK;
}

}  // namespace booster_t2
