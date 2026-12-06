#pragma once

#include <cstddef>

#include "booster_t2/action_sequence_backend.hpp"

namespace booster_t2 {

class MockActionSequenceBackend :
    public ActionSequenceBackend
{
public:
    void setFailureStep(
        int index);

    void setTimeoutStep(
        int index);

    std::size_t callCount() const;

    ActionExecutionResult execute(
        const ActionSequenceStep& step) override;

private:
    int failure_step_ = -1;
    int timeout_step_ = -1;

    std::size_t call_count_ = 0;
};

}  // namespace booster_t2
