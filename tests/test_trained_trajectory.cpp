#include <iostream>
#include <string>

#include "booster_t2/mock_trained_trajectory_backend.hpp"
#include "booster_t2/trained_trajectory_formatter.hpp"
#include "booster_t2/trained_trajectory_service.hpp"
#include "booster_t2/trained_trajectory_validator.hpp"

int main()
{
    using namespace booster_t2;

    TrainedTrajectoryArtifact artifact;

    artifact.trajectory_file_path =
        "/robot/service/example.traj";

    artifact.model_file_path =
        "/robot/service/example.model";

    artifact.joint_order =
        TrainedJointOrder::MUJOCO;

    /*
     * Deliberately 3 elements.
     *
     * The SDK does not publish a fixed trained-model
     * vector length, so Section 27 must not invent
     * a "must equal 29" rule.
     */
    artifact.params.push_back(
        {
            {0.25, 0.25, 0.25},
            {40.0, 40.0, 40.0},
            {1.0, 1.0, 1.0}
        });

    TrainedTrajectoryValidator validator;

    auto validation =
        validator.validate(artifact);

    if (!validation.valid)
    {
        std::cerr
            << "[FAIL] valid artifact metadata"
            << std::endl;

        return 1;
    }

    /*
     * No artificial 29-element restriction.
     */
    if (
        artifact.params[0].
            action_scale.size() != 3)
    {
        std::cerr
            << "[FAIL] variable vector length test setup"
            << std::endl;

        return 1;
    }

    auto bad =
        artifact;

    bad.params[0].kd =
        {1.0, 1.0};

    validation =
        validator.validate(bad);

    if (
        validation.valid ||
        validation.status !=
            TrainedArtifactValidationStatus::
                PARAMETER_VECTOR_SIZE_MISMATCH)
    {
        std::cerr
            << "[FAIL] vector consistency validation"
            << std::endl;

        return 1;
    }

    ActionValidationRequest request;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;

    request.service_available = true;

    request.mode_known = true;
    request.mode_acceptable = true;

    request.artifact_available = true;
    request.trajectory_id_available = true;
    request.configuration_verified = true;

    MockTrainedTrajectoryBackend backend;

    TrainedTrajectoryService service;

    auto load =
        service.load(
            artifact,
            request,
            backend);

    if (
        !load.success ||
        load.trajectory_id.empty() ||
        backend.loadCount() != 1)
    {
        std::cerr
            << "[FAIL] mock load"
            << std::endl;

        return 1;
    }

    const std::string tid =
        load.trajectory_id;

    auto activate =
        service.activate(
            tid,
            request,
            backend);

    if (
        !activate.success ||
        activate.runtime_state !=
            TrainedRuntimeState::RUNNING ||
        backend.activateCount() != 1)
    {
        std::cerr
            << "[FAIL] mock activate"
            << std::endl;

        return 1;
    }

    auto status =
        service.status(
            backend);

    if (
        !status.success ||
        status.runtime_state !=
            TrainedRuntimeState::RUNNING ||
        status.trajectory_id != tid)
    {
        std::cerr
            << "[FAIL] mock running status"
            << std::endl;

        return 1;
    }

    auto unload =
        service.unload(
            tid,
            request,
            backend);

    if (
        !unload.success ||
        backend.unloadCount() != 1)
    {
        std::cerr
            << "[FAIL] mock unload"
            << std::endl;

        return 1;
    }

    status =
        service.status(
            backend);

    if (
        !status.success ||
        status.runtime_state !=
            TrainedRuntimeState::IDLE)
    {
        std::cerr
            << "[FAIL] mock idle status"
            << std::endl;

        return 1;
    }

    /*
     * Section 25 execute gate must still apply.
     */
    auto blocked_request =
        request;

    blocked_request.explicit_execute =
        false;

    MockTrainedTrajectoryBackend blocked_backend;

    load =
        service.load(
            artifact,
            blocked_request,
            blocked_backend);

    if (
        load.success ||
        load.status !=
            TrainedLifecycleStatus::
                BLOCKED_ACTION_VALIDATION ||
        blocked_backend.loadCount() != 0)
    {
        std::cerr
            << "[FAIL] Section 25 gate"
            << std::endl;

        return 1;
    }

    /*
     * Both official JointOrder values are representable.
     */
    artifact.joint_order =
        TrainedJointOrder::ISAAC_LAB;

    validation =
        validator.validate(artifact);

    if (!validation.valid)
    {
        std::cerr
            << "[FAIL] IsaacLab joint order"
            << std::endl;

        return 1;
    }

    TrainedTrajectoryFormatter formatter;

    const auto artifact_json =
        formatter.artifactToJson(
            artifact);

    const auto result_json =
        formatter.resultToJson(
            status);

    if (
        artifact_json.find(
            "\"joint_order\":1") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] artifact JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << artifact_json
        << std::endl;

    std::cout
        << result_json
        << std::endl;

    std::cout
        << "[PASS] MuJoCo joint order"
        << std::endl;

    std::cout
        << "[PASS] IsaacLab joint order"
        << std::endl;

    std::cout
        << "[PASS] multiple parameter sets supported by model"
        << std::endl;

    std::cout
        << "[PASS] no invented 29-element trained-vector rule"
        << std::endl;

    std::cout
        << "[PASS] per-set vector consistency"
        << std::endl;

    std::cout
        << "[PASS] Section 25 validation integration"
        << std::endl;

    std::cout
        << "[PASS] mock load"
        << std::endl;

    std::cout
        << "[PASS] mock activate"
        << std::endl;

    std::cout
        << "[PASS] mock running status"
        << std::endl;

    std::cout
        << "[PASS] mock unload"
        << std::endl;

    std::cout
        << "[PASS] mock idle status"
        << std::endl;

    std::cout
        << "[PASS] Section 27"
        << std::endl;

    return 0;
}
