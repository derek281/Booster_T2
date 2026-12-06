#pragma once

#include <string>

#include "booster_t2/trained_trajectory.hpp"

namespace booster_t2 {

class TrainedTrajectoryBackend
{
public:
    virtual ~TrainedTrajectoryBackend() = default;

    virtual int load(
        const TrainedTrajectoryArtifact& artifact,
        std::string& trajectory_id) = 0;

    virtual int activate(
        const std::string& trajectory_id) = 0;

    virtual int unload(
        const std::string& trajectory_id) = 0;

    virtual TrainedRuntimeStatus getStatus() = 0;
};

}  // namespace booster_t2
