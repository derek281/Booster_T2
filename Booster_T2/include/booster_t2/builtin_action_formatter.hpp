#pragma once

#include <string>

#include "booster_t2/builtin_action.hpp"

namespace booster_t2 {

class BuiltinActionFormatter
{
public:
    std::string toText(
        const BuiltinActionResult& result) const;

    std::string toJson(
        const BuiltinActionResult& result) const;
};

}  // namespace booster_t2
