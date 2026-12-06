#pragma once

#include <string>

#include "booster_t2/linear_motion.hpp"

namespace booster_t2 {

class LinearMotionFormatter
{
public:
    std::string toText(
        const LinearMotionResult& result) const;

    std::string toJson(
        const LinearMotionResult& result) const;
};

}  // namespace booster_t2
