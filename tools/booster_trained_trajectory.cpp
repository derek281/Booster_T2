#include <iostream>

#include "booster_t2/mock_trained_trajectory_backend.hpp"
#include "booster_t2/trained_trajectory_formatter.hpp"
#include "booster_t2/trained_trajectory_service.hpp"

int main()
{
    using namespace booster_t2;

    TrainedTrajectoryArtifact artifact;

    artifact.trajectory_file_path =
        "/robot/service/demo.traj";

    artifact.model_file_path =
        "/robot/service/demo.model";

    artifact.joint_order =
        TrainedJointOrder::MUJOCO;

    artifact.params.push_back(
        {
            {0.2, 0.2, 0.2},
            {40.0, 40.0, 40.0},
            {1.0, 1.0, 1.0}
        });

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
    TrainedTrajectoryFormatter formatter;

    auto load =
        service.load(
            artifact,
            request,
            backend);

    std::cout
        << formatter.resultToJson(load)
        << std::endl;

    if (!load.success)
    {
        return 1;
    }

    auto activate =
        service.activate(
            load.trajectory_id,
            request,
            backend);

    std::cout
        << formatter.resultToJson(activate)
        << std::endl;

    if (!activate.success)
    {
        return 1;
    }

    auto running =
        service.status(
            backend);

    std::cout
        << formatter.resultToJson(running)
        << std::endl;

    auto unload =
        service.unload(
            load.trajectory_id,
            request,
            backend);

    std::cout
        << formatter.resultToJson(unload)
        << std::endl;

    return
        unload.success
            ? 0
            : 1;
}
