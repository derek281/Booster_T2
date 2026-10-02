#include "booster_t2/arm_state_service.hpp"

#include "booster_t2/arm_state_validator.hpp"

namespace booster_t2 {

bool ArmStateService::read(
    ArmStateSource& source,
    ArmState& state) const
{
    if (!source.read(state))
    {
        state.connected = false;
        state.valid = false;
        state.health =
            ArmStateHealth::DISCONNECTED;

        return false;
    }

    ArmStateValidator validator;

    const auto validation =
        validator.validate(state);

    state.valid =
        validation.overall_valid;

    state.health =
        state.valid
            ? ArmStateHealth::OK
            : ArmStateHealth::INVALID;

    return state.valid;
}

}  // namespace booster_t2
