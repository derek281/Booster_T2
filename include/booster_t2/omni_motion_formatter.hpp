#pragma once

#include <string>

#include "booster_t2/omni_motion.hpp"

namespace booster_t2 {

class OmniMotionFormatter
{
public:
    std::string toText(
        const OmniMotionResult& result) const;

    std::string toJson(
        const OmniMotionResult& result) const;
};

}  // namespace booster_t2
