#include "booster_t2/trained_trajectory_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string
TrainedTrajectoryFormatter::artifactToJson(
    const TrainedTrajectoryArtifact& artifact) const
{
    std::ostringstream out;

    out
        << "{"
        << "\"traj_file_path\":\""
        << artifact.trajectory_file_path
        << "\","
        << "\"model\":{"
        << "\"file_path\":\""
        << artifact.model_file_path
        << "\","
        << "\"joint_order\":"
        << static_cast<int>(
               artifact.joint_order)
        << ","
        << "\"params\":[";

    for (
        std::size_t i = 0;
        i < artifact.params.size();
        ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        const auto& p =
            artifact.params[i];

        out << "{";

        out << "\"action_scale\":[";
        for (
            std::size_t j = 0;
            j < p.action_scale.size();
            ++j)
        {
            if (j != 0)
            {
                out << ",";
            }

            out << p.action_scale[j];
        }
        out << "],";

        out << "\"kp\":[";
        for (
            std::size_t j = 0;
            j < p.kp.size();
            ++j)
        {
            if (j != 0)
            {
                out << ",";
            }

            out << p.kp[j];
        }
        out << "],";

        out << "\"kd\":[";
        for (
            std::size_t j = 0;
            j < p.kd.size();
            ++j)
        {
            if (j != 0)
            {
                out << ",";
            }

            out << p.kd[j];
        }

        out << "]}";
    }

    out
        << "]"
        << "}"
        << "}";

    return out.str();
}

std::string
TrainedTrajectoryFormatter::resultToJson(
    const TrainedLifecycleResult& result) const
{
    std::ostringstream out;

    out
        << "{"
        << "\"status\":\""
        << trainedLifecycleStatusToString(
               result.status)
        << "\","
        << "\"success\":"
        << (result.success ? "true" : "false")
        << ","
        << "\"trajectory_id\":\""
        << result.trajectory_id
        << "\","
        << "\"runtime_state\":\""
        << trainedRuntimeStateToString(
               result.runtime_state)
        << "\","
        << "\"rpc_code\":"
        << result.rpc_code
        << "}";

    return out.str();
}

}  // namespace booster_t2
