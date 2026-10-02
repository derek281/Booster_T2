#include "booster_t2/trained_trajectory.hpp"

namespace booster_t2 {

const char*
trainedJointOrderToString(
    TrainedJointOrder order)
{
    switch (order)
    {
        case TrainedJointOrder::MUJOCO:
            return "MUJOCO";

        case TrainedJointOrder::ISAAC_LAB:
            return "ISAAC_LAB";
    }

    return "UNKNOWN";
}

const char*
trainedArtifactValidationStatusToString(
    TrainedArtifactValidationStatus status)
{
    switch (status)
    {
        case TrainedArtifactValidationStatus::VALID:
            return "VALID";

        case TrainedArtifactValidationStatus::
            EMPTY_TRAJECTORY_PATH:
            return "EMPTY_TRAJECTORY_PATH";

        case TrainedArtifactValidationStatus::
            EMPTY_MODEL_PATH:
            return "EMPTY_MODEL_PATH";

        case TrainedArtifactValidationStatus::
            EMPTY_PARAMETER_SETS:
            return "EMPTY_PARAMETER_SETS";

        case TrainedArtifactValidationStatus::
            EMPTY_PARAMETER_VECTOR:
            return "EMPTY_PARAMETER_VECTOR";

        case TrainedArtifactValidationStatus::
            PARAMETER_VECTOR_SIZE_MISMATCH:
            return "PARAMETER_VECTOR_SIZE_MISMATCH";
    }

    return "UNKNOWN";
}

const char*
trainedRuntimeStateToString(
    TrainedRuntimeState state)
{
    switch (state)
    {
        case TrainedRuntimeState::IDLE:
            return "IDLE";

        case TrainedRuntimeState::RUNNING:
            return "RUNNING";

        case TrainedRuntimeState::UNKNOWN:
            return "UNKNOWN";
    }

    return "UNKNOWN";
}

const char*
trainedLifecycleStatusToString(
    TrainedLifecycleStatus status)
{
    switch (status)
    {
        case TrainedLifecycleStatus::SUCCESS:
            return "SUCCESS";

        case TrainedLifecycleStatus::
            BLOCKED_ARTIFACT:
            return "BLOCKED_ARTIFACT";

        case TrainedLifecycleStatus::
            BLOCKED_ACTION_VALIDATION:
            return "BLOCKED_ACTION_VALIDATION";

        case TrainedLifecycleStatus::
            BACKEND_LOAD_FAILED:
            return "BACKEND_LOAD_FAILED";

        case TrainedLifecycleStatus::
            BACKEND_ACTIVATE_FAILED:
            return "BACKEND_ACTIVATE_FAILED";

        case TrainedLifecycleStatus::
            BACKEND_UNLOAD_FAILED:
            return "BACKEND_UNLOAD_FAILED";

        case TrainedLifecycleStatus::
            BACKEND_STATUS_FAILED:
            return "BACKEND_STATUS_FAILED";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
