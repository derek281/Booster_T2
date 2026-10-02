#pragma once

#include "booster_t2/end_effector_capability.hpp"

namespace booster_t2 {

class EndEffectorGuard
{
public:
    bool allowForT2(
        EndEffectorOperation operation) const;
};

}  // namespace booster_t2
