#include "booster_t2/trained_trajectory_validator.hpp"

namespace booster_t2 {

TrainedArtifactValidationResult
TrainedTrajectoryValidator::validate(
    const TrainedTrajectoryArtifact& artifact) const
{
    TrainedArtifactValidationResult result;

    if (artifact.trajectory_file_path.empty())
    {
        result.valid = false;

        result.status =
            TrainedArtifactValidationStatus::
                EMPTY_TRAJECTORY_PATH;

        result.reason =
            "Trajectory file path is empty";

        return result;
    }

    if (artifact.model_file_path.empty())
    {
        result.valid = false;

        result.status =
            TrainedArtifactValidationStatus::
                EMPTY_MODEL_PATH;

        result.reason =
            "Model file path is empty";

        return result;
    }

    if (artifact.params.empty())
    {
        result.valid = false;

        result.status =
            TrainedArtifactValidationStatus::
                EMPTY_PARAMETER_SETS;

        result.reason =
            "At least one model parameter set is required";

        return result;
    }

    for (
        std::size_t i = 0;
        i < artifact.params.size();
        ++i)
    {
        const auto& p =
            artifact.params[i];

        if (
            p.action_scale.empty() ||
            p.kp.empty() ||
            p.kd.empty())
        {
            result.valid = false;

            result.status =
                TrainedArtifactValidationStatus::
                    EMPTY_PARAMETER_VECTOR;

            result.reason =
                "Parameter vectors must not be empty";

            return result;
        }

        /*
         * APPLICATION CONSISTENCY POLICY:
         *
         * The SDK describes all three arrays as per-joint
         * vectors ordered by joint_order_. It does not publish
         * a required T2 vector length.
         *
         * We therefore require the three arrays inside one
         * parameter set to agree with each other, but we do
         * NOT require 29 elements.
         */
        if (
            p.action_scale.size() !=
                p.kp.size() ||
            p.action_scale.size() !=
                p.kd.size())
        {
            result.valid = false;

            result.status =
                TrainedArtifactValidationStatus::
                    PARAMETER_VECTOR_SIZE_MISMATCH;

            result.reason =
                "action_scale/kp/kd lengths differ";

            return result;
        }
    }

    result.valid = true;

    result.status =
        TrainedArtifactValidationStatus::VALID;

    result.reason =
        "Artifact metadata passed application validation";

    return result;
}

}  // namespace booster_t2
