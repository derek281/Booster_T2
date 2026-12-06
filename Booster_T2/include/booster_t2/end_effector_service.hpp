#pragma once

#include "booster_t2/end_effector_capability.hpp"

namespace booster_t2 {

class EndEffectorService
{
public:
    EndEffectorCapability queryT2(
        EndEffectorOperation operation) const;
};

}  // namespace booster_t2
