#pragma once

#include <string>

#include "booster_t2/action_sequence.hpp"

namespace booster_t2 {

class ActionSequenceFormatter
{
public:
    std::string toText(
        const ActionSequenceResult& result) const;

    std::string toJson(
        const ActionSequenceResult& result) const;
};

}  // namespace booster_t2
