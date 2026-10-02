#include "booster_t2/mock_action_sequence_backend.hpp"

namespace booster_t2 {

void
MockActionSequenceBackend::setFailureStep(
    int index)
{
    failure_step_ = index;
}

void
MockActionSequenceBackend::setTimeoutStep(
    int index)
{
    timeout_step_ = index;
}

std::size_t
MockActionSequenceBackend::callCount() const
{
    return call_count_;
}

ActionExecutionResult
MockActionSequenceBackend::execute(
    const ActionSequenceStep& step)
{
    const int index =
        static_cast<int>(call_count_);

    ++call_count_;

    ActionExecutionResult result;

    if (index == timeout_step_)
    {
        result.success = false;
        result.timed_out = true;
        result.rpc_code = 0;
        result.reason =
            "Synthetic timeout";

        return result;
    }

    if (index == failure_step_)
    {
        result.success = false;
        result.timed_out = false;
        result.rpc_code = -1;
        result.reason =
            "Synthetic execution failure";

        return result;
    }

    result.success = true;
    result.timed_out = false;
    result.rpc_code = 0;

    result.reason =
        std::string(
            "Synthetic success for ") +
        extendedActionToString(
            step.action);

    return result;
}

}  // namespace booster_t2
