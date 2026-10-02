#pragma once

#include <string>

#include "booster_t2/turning_motion.hpp"

namespace booster_t2 {

class TurningMotionFormatter
{
public:
    std::string toText(
        const TurningMotionResult& result) const;

    std::string toJson(
        const TurningMotionResult& result) const;
};

}  // namespace booster_t2
