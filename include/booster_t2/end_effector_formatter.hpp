#pragma once

#include <string>

#include "booster_t2/end_effector_capability.hpp"

namespace booster_t2 {

class EndEffectorFormatter
{
public:
    std::string toText(
        const EndEffectorCapability& capability) const;

    std::string toJson(
        const EndEffectorCapability& capability) const;
};

}  // namespace booster_t2
