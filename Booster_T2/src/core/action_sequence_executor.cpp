#include "booster_t2/action_sequence_executor.hpp"

#include "booster_t2/action_validation_service.hpp"

namespace booster_t2 {

ActionSequenceResult
ActionSequenceExecutor::execute(
    const ActionSequenceDefinition& sequence,
    const ActionValidationRequest& base_request,
    ActionSequenceBackend& backend) const
{
    ActionSequenceResult result;

    result.sequence_name =
        sequence.name;

    if (sequence.steps.empty())
    {
        result.status =
            ActionSequenceStatus::
                FAILED_SEQUENCE;

        result.reason =
            "Sequence has no steps";

        return result;
    }

    result.status =
        ActionSequenceStatus::RUNNING;

    ActionValidationService validation_service;

    for (
        std::size_t index = 0;
        index < sequence.steps.size();
        ++index)
    {
        const auto& step =
            sequence.steps[index];

        ActionSequenceStepResult step_result;

        step_result.index = index;
        step_result.name = step.name;
        step_result.action = step.action;

        ActionValidationRequest request =
            base_request;

        request.action =
            step.action;

        if (step.requires_artifact)
        {
            request.artifact_available =
                base_request.artifact_available;
        }

        if (step.requires_trajectory_id)
        {
            request.trajectory_id_available =
                base_request.trajectory_id_available;
        }

        if (step.requires_configuration)
        {
            request.configuration_verified =
                base_request.configuration_verified;
        }

        const auto validation =
            validation_service.evaluate(
                request);

        if (!validation.authorized)
        {
            step_result.validation_passed =
                false;

            step_result.reason =
                validation.reason;

            result.steps.push_back(
                step_result);

            result.status =
                ActionSequenceStatus::
                    BLOCKED_VALIDATION;

            result.reason =
                "Sequence stopped by action validation";

            return result;
        }

        step_result.validation_passed =
            true;

        step_result.execution_attempted =
            true;

        const auto execution =
            backend.execute(step);

        if (execution.timed_out)
        {
            step_result.execution_succeeded =
                false;

            step_result.reason =
                execution.reason;

            result.steps.push_back(
                step_result);

            result.status =
                ActionSequenceStatus::
                    FAILED_TIMEOUT;

            result.reason =
                "Sequence stopped by timeout";

            return result;
        }

        if (!execution.success)
        {
            step_result.execution_succeeded =
                false;

            step_result.reason =
                execution.reason;

            result.steps.push_back(
                step_result);

            result.status =
                ActionSequenceStatus::
                    FAILED_EXECUTION;

            result.reason =
                "Sequence stopped by execution failure";

            return result;
        }

        step_result.execution_succeeded =
            true;

        step_result.reason =
            execution.reason;

        result.steps.push_back(
            step_result);

        ++result.completed_steps;
    }

    result.status =
        ActionSequenceStatus::COMPLETED;

    result.reason =
        "All sequence steps completed";

    return result;
}

}  // namespace booster_t2
