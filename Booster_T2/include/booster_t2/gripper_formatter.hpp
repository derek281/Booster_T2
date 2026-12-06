#pragma once

#include <string>

#include "booster_t2/gripper_control.hpp"

namespace booster_t2 {

class GripperFormatter
{
public:
    std::string toText(
        const GripperResult& result) const;

    std::string toJson(
        const GripperResult& result) const;
};

}  // namespace booster_t2
