#include "booster_t2/gripper_gate.hpp"

#include "booster_t2/gripper_validator.hpp"

namespace booster_t2 {

GripperStatus
GripperGate::evaluate(
    const GripperRequest& request) const
{
    GripperValidator validator;

    if (!validator.valid(request.command))
    {
        return GripperStatus::INVALID_PARAMETER;
    }

    if (
        !request.hardware_enabled ||
        !request.commands_enabled ||
        !request.explicit_execute)
    {
        return GripperStatus::BLOCKED;
    }

    if (!request.service_available)
    {
        return GripperStatus::SERVICE_UNAVAILABLE;
    }

    if (
        !request.hand_catalog_available ||
        !request.compatible_gripper_confirmed)
    {
        return GripperStatus::HARDWARE_UNAVAILABLE;
    }

    if (!request.mode_query_valid)
    {
        return GripperStatus::BLOCKED;
    }

    if (request.damping_mode)
    {
        return GripperStatus::DAMPING_MODE;
    }

    return GripperStatus::READY;
}

}  // namespace booster_t2
