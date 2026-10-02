#pragma once

#include <string>

#include "booster_t2/trained_trajectory_backend.hpp"

namespace booster_t2 {

class MockTrainedTrajectoryBackend :
    public TrainedTrajectoryBackend
{
public:
    int load(
        const TrainedTrajectoryArtifact& artifact,
        std::string& trajectory_id) override;

    int activate(
        const std::string& trajectory_id) override;

    int unload(
        const std::string& trajectory_id) override;

    TrainedRuntimeStatus getStatus() override;

    std::size_t loadCount() const;
    std::size_t activateCount() const;
    std::size_t unloadCount() const;

private:
    bool loaded_ = false;
    bool running_ = false;

    std::string trajectory_id_;

    std::size_t load_count_ = 0;
    std::size_t activate_count_ = 0;
    std::size_t unload_count_ = 0;
};

}  // namespace booster_t2
