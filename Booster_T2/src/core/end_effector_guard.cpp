#include "booster_t2/end_effector_guard.hpp"

#include "booster_t2/t2_end_effector_capabilities.hpp"

namespace booster_t2 {

bool
EndEffectorGuard::allowForT2(
    EndEffectorOperation operation) const
{
    T2EndEffectorCapabilities capabilities;

    const auto result =
        capabilities.query(operation);

    return result.command_allowed;
}

}  // namespace booster_t2
