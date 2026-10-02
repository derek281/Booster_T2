#pragma once

#include <string>
#include <vector>

namespace booster_t2 {

enum class TrainedJointOrder
{
    MUJOCO = 0,
    ISAAC_LAB = 1
};

struct TrainedModelParameterSet
{
    std::vector<double> action_scale;
    std::vector<double> kp;
    std::vector<double> kd;
};

struct TrainedTrajectoryArtifact
{
    std::string trajectory_file_path;
    std::string model_file_path;

    std::vector<TrainedModelParameterSet> params;

    TrainedJointOrder joint_order =
        TrainedJointOrder::MUJOCO;
};

enum class TrainedArtifactValidationStatus
{
    VALID = 0,

    EMPTY_TRAJECTORY_PATH,
    EMPTY_MODEL_PATH,
    EMPTY_PARAMETER_SETS,
    EMPTY_PARAMETER_VECTOR,
    PARAMETER_VECTOR_SIZE_MISMATCH
};

struct TrainedArtifactValidationResult
{
    TrainedArtifactValidationStatus status =
        TrainedArtifactValidationStatus::VALID;

    bool valid = true;

    std::string reason;
};

enum class TrainedRuntimeState
{
    IDLE = 0,
    RUNNING,
    UNKNOWN
};

struct TrainedRuntimeStatus
{
    bool success = false;

    TrainedRuntimeState state =
        TrainedRuntimeState::UNKNOWN;

    std::string trajectory_id;

    int rpc_code = 0;

    std::string reason;
};

enum class TrainedLifecycleStatus
{
    SUCCESS = 0,

    BLOCKED_ARTIFACT,
    BLOCKED_ACTION_VALIDATION,

    BACKEND_LOAD_FAILED,
    BACKEND_ACTIVATE_FAILED,
    BACKEND_UNLOAD_FAILED,
    BACKEND_STATUS_FAILED
};

struct TrainedLifecycleResult
{
    TrainedLifecycleStatus status =
        TrainedLifecycleStatus::SUCCESS;

    bool success = false;

    std::string trajectory_id;

    TrainedRuntimeState runtime_state =
        TrainedRuntimeState::UNKNOWN;

    int rpc_code = 0;

    std::string reason;
};

const char* trainedJointOrderToString(
    TrainedJointOrder order);

const char* trainedArtifactValidationStatusToString(
    TrainedArtifactValidationStatus status);

const char* trainedRuntimeStateToString(
    TrainedRuntimeState state);

const char* trainedLifecycleStatusToString(
    TrainedLifecycleStatus status);

}  // namespace booster_t2
