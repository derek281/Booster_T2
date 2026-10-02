#pragma once

#include <string>

#include "booster_t2/action_validation.hpp"
#include "booster_t2/trained_trajectory.hpp"
#include "booster_t2/trained_trajectory_backend.hpp"

namespace booster_t2 {

class TrainedTrajectoryService
{
public:
    TrainedLifecycleResult load(
        const TrainedTrajectoryArtifact& artifact,
        const ActionValidationRequest& base_request,
        TrainedTrajectoryBackend& backend) const;

    TrainedLifecycleResult activate(
        const std::string& trajectory_id,
        const ActionValidationRequest& base_request,
        TrainedTrajectoryBackend& backend) const;

    TrainedLifecycleResult unload(
        const std::string& trajectory_id,
        const ActionValidationRequest& base_request,
        TrainedTrajectoryBackend& backend) const;

    TrainedLifecycleResult status(
        TrainedTrajectoryBackend& backend) const;
};

}  // namespace booster_t2
