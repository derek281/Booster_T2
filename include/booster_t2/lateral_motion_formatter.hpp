#pragma once

#include <string>

#include "booster_t2/lateral_motion.hpp"

namespace booster_t2 {

class LateralMotionFormatter
{
public:
    std::string toText(
        const LateralMotionResult& result) const;

    std::string toJson(
        const LateralMotionResult& result) const;
};

}  // namespace booster_t2
