#pragma once

#include <string>

#include "booster_t2/posture_control.hpp"

namespace booster_t2 {

class PostureFormatter
{
public:
    std::string toText(
        const PostureCommandResult& result) const;

    std::string toJson(
        const PostureCommandResult& result) const;
};

}  // namespace booster_t2
