#pragma once

#include <string>

#include "booster_t2/locomotion_supervisor.hpp"

namespace booster_t2 {

class LocomotionSupervisorFormatter
{
public:
    std::string toText(
        const LocomotionSupervisorDecision& decision) const;

    std::string toJson(
        const LocomotionSupervisorDecision& decision) const;
};

}  // namespace booster_t2
