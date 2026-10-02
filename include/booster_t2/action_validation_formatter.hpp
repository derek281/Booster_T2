#pragma once

#include <string>

#include "booster_t2/action_validation.hpp"

namespace booster_t2 {

class ActionValidationFormatter
{
public:
    std::string toText(
        const ActionValidationResult& result) const;

    std::string toJson(
        const ActionValidationResult& result) const;
};

}  // namespace booster_t2
