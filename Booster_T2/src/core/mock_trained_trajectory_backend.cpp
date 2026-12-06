#include "booster_t2/mock_trained_trajectory_backend.hpp"

namespace booster_t2 {

int
MockTrainedTrajectoryBackend::load(
    const TrainedTrajectoryArtifact&,
    std::string& trajectory_id)
{
    ++load_count_;

    loaded_ = true;
    running_ = false;

    trajectory_id_ =
        "mock-trained-trajectory-001";

    trajectory_id =
        trajectory_id_;

    return 0;
}

int
MockTrainedTrajectoryBackend::activate(
    const std::string& trajectory_id)
{
    ++activate_count_;

    if (
        !loaded_ ||
        trajectory_id.empty() ||
        trajectory_id != trajectory_id_)
    {
        return -1;
    }

    running_ = true;

    return 0;
}

int
MockTrainedTrajectoryBackend::unload(
    const std::string& trajectory_id)
{
    ++unload_count_;

    if (
        !loaded_ ||
        trajectory_id.empty() ||
        trajectory_id != trajectory_id_)
    {
        return -1;
    }

    loaded_ = false;
    running_ = false;
    trajectory_id_.clear();

    return 0;
}

TrainedRuntimeStatus
MockTrainedTrajectoryBackend::getStatus()
{
    TrainedRuntimeStatus status;

    status.success = true;
    status.rpc_code = 0;

    if (running_)
    {
        status.state =
            TrainedRuntimeState::RUNNING;

        status.trajectory_id =
            trajectory_id_;
    }
    else
    {
        status.state =
            TrainedRuntimeState::IDLE;

        if (loaded_)
        {
            status.trajectory_id =
                trajectory_id_;
        }
    }

    status.reason =
        "Mock trained trajectory status";

    return status;
}

std::size_t
MockTrainedTrajectoryBackend::loadCount() const
{
    return load_count_;
}

std::size_t
MockTrainedTrajectoryBackend::activateCount() const
{
    return activate_count_;
}

std::size_t
MockTrainedTrajectoryBackend::unloadCount() const
{
    return unload_count_;
}

}  // namespace booster_t2
