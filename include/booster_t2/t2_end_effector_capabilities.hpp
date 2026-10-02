#pragma once

#include "booster_t2/end_effector_capability.hpp"

namespace booster_t2 {

class T2EndEffectorCapabilities
{
public:
    EndEffectorCapability query(
        EndEffectorOperation operation) const;
};

}  // namespace booster_t2
