#pragma once

#include <string>

#include "booster_t2/action_sequence.hpp"

namespace booster_t2 {

struct ActionExecutionResult
{
    bool success = false;
    bool timed_out = false;

    int rpc_code = 0;

    std::string reason;
};

class ActionSequenceBackend
{
public:
    virtual ~ActionSequenceBackend() = default;

    virtual ActionExecutionResult execute(
        const ActionSequenceStep& step) = 0;
};

}  // namespace booster_t2
