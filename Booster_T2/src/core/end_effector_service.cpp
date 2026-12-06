#include "booster_t2/end_effector_service.hpp"

#include "booster_t2/t2_end_effector_capabilities.hpp"

namespace booster_t2 {

EndEffectorCapability
EndEffectorService::queryT2(
    EndEffectorOperation operation) const
{
    T2EndEffectorCapabilities capabilities;

    return capabilities.query(operation);
}

}  // namespace booster_t2
