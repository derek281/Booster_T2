#include "booster_t2/dexterous_hand_gate.hpp"

#include "booster_t2/dexterous_hand_validator.hpp"

namespace booster_t2 {

DexterousStatus
DexterousHandGate::evaluate(
    const DexterousRequest& request) const
{
    DexterousHandValidator validator;

    const auto validation =
        validator.validate(request.command);

    if (validation != DexterousStatus::READY)
    {
        return validation;
    }

    if (
        !request.hardware_enabled ||
        !request.commands_enabled ||
        !request.explicit_execute)
    {
        return DexterousStatus::BLOCKED;
    }

    if (!request.service_available)
    {
        return DexterousStatus::
            SERVICE_UNAVAILABLE;
    }

    if (
        !request.hand_catalog_available ||
        !request.compatible_hand_confirmed)
    {
        return DexterousStatus::
            HARDWARE_UNAVAILABLE;
    }

    if (!request.mode_query_valid)
    {
        return DexterousStatus::BLOCKED;
    }

    if (request.damping_mode)
    {
        return DexterousStatus::
            DAMPING_MODE;
    }

    return DexterousStatus::READY;
}

}  // namespace booster_t2
