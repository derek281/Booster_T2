#pragma once

#include <string>
#include <vector>

#include "booster_t2/extended_action_capability.hpp"

namespace booster_t2 {

class ExtendedActionFormatter
{
public:
    std::string toText(
        const std::vector<ExtendedActionCapability>& catalog) const;

    std::string toJson(
        const std::vector<ExtendedActionCapability>& catalog) const;
};

}  // namespace booster_t2
