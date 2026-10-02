#pragma once

#include <string>

#include "booster_t2/head_control.hpp"

namespace booster_t2 {

class HeadControlFormatter
{
public:
    std::string toText(
        const HeadCommandResult& result) const;

    std::string toJson(
        const HeadCommandResult& result) const;
};

}  // namespace booster_t2
