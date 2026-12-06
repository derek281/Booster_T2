#pragma once

#include <string>

#include "booster_t2/trained_trajectory.hpp"

namespace booster_t2 {

class TrainedTrajectoryFormatter
{
public:
    std::string artifactToJson(
        const TrainedTrajectoryArtifact& artifact) const;

    std::string resultToJson(
        const TrainedLifecycleResult& result) const;
};

}  // namespace booster_t2
