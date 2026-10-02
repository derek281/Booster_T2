#pragma once

#include "booster_t2/trained_trajectory.hpp"

namespace booster_t2 {

class TrainedTrajectoryValidator
{
public:
    TrainedArtifactValidationResult validate(
        const TrainedTrajectoryArtifact& artifact) const;
};

}  // namespace booster_t2
