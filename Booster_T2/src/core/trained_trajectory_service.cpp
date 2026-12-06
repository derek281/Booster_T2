#include "booster_t2/trained_trajectory_service.hpp"

#include "booster_t2/action_validation_service.hpp"
#include "booster_t2/trained_trajectory_validator.hpp"

namespace booster_t2 {

TrainedLifecycleResult
TrainedTrajectoryService::load(
    const TrainedTrajectoryArtifact& artifact,
    const ActionValidationRequest& base_request,
    TrainedTrajectoryBackend& backend) const
{
    TrainedLifecycleResult result;

    TrainedTrajectoryValidator artifact_validator;

    const auto artifact_result =
        artifact_validator.validate(artifact);

    if (!artifact_result.valid)
    {
        result.status =
            TrainedLifecycleStatus::
                BLOCKED_ARTIFACT;

        result.reason =
            artifact_result.reason;

        return result;
    }

    ActionValidationRequest request =
        base_request;

    request.action =
        ExtendedAction::
            LOAD_CUSTOM_TRAINED_TRAJ;

    request.artifact_available = true;

    ActionValidationService validation_service;

    const auto validation =
        validation_service.evaluate(request);

    if (!validation.authorized)
    {
        result.status =
            TrainedLifecycleStatus::
                BLOCKED_ACTION_VALIDATION;

        result.reason =
            validation.reason;

        return result;
    }

    std::string tid;

    const int rc =
        backend.load(
            artifact,
            tid);

    result.rpc_code = rc;

    if (
        rc != 0 ||
        tid.empty())
    {
        result.status =
            TrainedLifecycleStatus::
                BACKEND_LOAD_FAILED;

        result.reason =
            "Backend failed to load trained trajectory";

        return result;
    }

    result.success = true;

    result.status =
        TrainedLifecycleStatus::SUCCESS;

    result.trajectory_id =
        tid;

    result.runtime_state =
        TrainedRuntimeState::IDLE;

    result.reason =
        "Trained trajectory loaded";

    return result;
}

TrainedLifecycleResult
TrainedTrajectoryService::activate(
    const std::string& trajectory_id,
    const ActionValidationRequest& base_request,
    TrainedTrajectoryBackend& backend) const
{
    TrainedLifecycleResult result;

    ActionValidationRequest request =
        base_request;

    request.action =
        ExtendedAction::
            ACTIVATE_CUSTOM_TRAINED_TRAJ;

    request.trajectory_id_available =
        !trajectory_id.empty();

    ActionValidationService validation_service;

    const auto validation =
        validation_service.evaluate(request);

    if (!validation.authorized)
    {
        result.status =
            TrainedLifecycleStatus::
                BLOCKED_ACTION_VALIDATION;

        result.reason =
            validation.reason;

        return result;
    }

    const int rc =
        backend.activate(
            trajectory_id);

    result.rpc_code = rc;

    if (rc != 0)
    {
        result.status =
            TrainedLifecycleStatus::
                BACKEND_ACTIVATE_FAILED;

        result.reason =
            "Backend failed to activate trained trajectory";

        return result;
    }

    result.success = true;

    result.status =
        TrainedLifecycleStatus::SUCCESS;

    result.trajectory_id =
        trajectory_id;

    result.runtime_state =
        TrainedRuntimeState::RUNNING;

    result.reason =
        "Trained trajectory activated";

    return result;
}

TrainedLifecycleResult
TrainedTrajectoryService::unload(
    const std::string& trajectory_id,
    const ActionValidationRequest& base_request,
    TrainedTrajectoryBackend& backend) const
{
    TrainedLifecycleResult result;

    ActionValidationRequest request =
        base_request;

    request.action =
        ExtendedAction::
            UNLOAD_CUSTOM_TRAINED_TRAJ;

    request.trajectory_id_available =
        !trajectory_id.empty();

    ActionValidationService validation_service;

    const auto validation =
        validation_service.evaluate(request);

    if (!validation.authorized)
    {
        result.status =
            TrainedLifecycleStatus::
                BLOCKED_ACTION_VALIDATION;

        result.reason =
            validation.reason;

        return result;
    }

    const int rc =
        backend.unload(
            trajectory_id);

    result.rpc_code = rc;

    if (rc != 0)
    {
        result.status =
            TrainedLifecycleStatus::
                BACKEND_UNLOAD_FAILED;

        result.reason =
            "Backend failed to unload trained trajectory";

        return result;
    }

    result.success = true;

    result.status =
        TrainedLifecycleStatus::SUCCESS;

    result.runtime_state =
        TrainedRuntimeState::IDLE;

    result.reason =
        "Trained trajectory unloaded";

    return result;
}

TrainedLifecycleResult
TrainedTrajectoryService::status(
    TrainedTrajectoryBackend& backend) const
{
    TrainedLifecycleResult result;

    const auto runtime =
        backend.getStatus();

    result.rpc_code =
        runtime.rpc_code;

    result.runtime_state =
        runtime.state;

    result.trajectory_id =
        runtime.trajectory_id;

    if (!runtime.success)
    {
        result.status =
            TrainedLifecycleStatus::
                BACKEND_STATUS_FAILED;

        result.reason =
            runtime.reason;

        return result;
    }

    result.success = true;

    result.status =
        TrainedLifecycleStatus::SUCCESS;

    result.reason =
        runtime.reason;

    return result;
}

}  // namespace booster_t2
