#include "booster_t2/arm_state_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
ArmStateFormatter::toText(
    const ArmState& state) const
{
    std::ostringstream out;

    out
        << "health="
        << armStateHealthToString(state.health)
        << "\n"

        << "connected="
        << (state.connected ? "true" : "false")
        << "\n"

        << "valid="
        << (state.valid ? "true" : "false")
        << "\n"

        << "left_joint_count="
        << state.left.size()
        << "\n"

        << "right_joint_count="
        << state.right.size()
        << "\n";

    out
        << std::fixed
        << std::setprecision(4);

    for (const auto& j : state.left)
    {
        out
            << "left["
            << j.joint_index
            << "] "
            << j.name
            << " dq="
            << j.dq
            << " ddq="
            << j.ddq
            << " tau_est="
            << j.tau_est
            << "\n";
    }

    for (const auto& j : state.right)
    {
        out
            << "right["
            << j.joint_index
            << "] "
            << j.name
            << " dq="
            << j.dq
            << " ddq="
            << j.ddq
            << " tau_est="
            << j.tau_est
            << "\n";
    }

    out
        << "source="
        << state.source
        << "\n"

        << "message="
        << state.message
        << "\n";

    return out.str();
}

std::string
ArmStateFormatter::toJson(
    const ArmState& state) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6);

    out
        << "{"

        << "\"health\":\""
        << armStateHealthToString(state.health)
        << "\","

        << "\"connected\":"
        << (state.connected ? "true" : "false")
        << ","

        << "\"valid\":"
        << (state.valid ? "true" : "false")
        << ","

        << "\"sequence\":"
        << state.sequence
        << ","

        << "\"timestamp_ns\":"
        << state.timestamp_ns
        << ","

        << "\"age_ns\":"
        << state.age_ns
        << ","

        << "\"left\":[";

    for (std::size_t i = 0;
         i < state.left.size();
         ++i)
    {
        const auto& j =
            state.left[i];

        if (i != 0)
        {
            out << ",";
        }

        out
            << "{"
            << "\"index\":"
            << j.joint_index
            << ","
            << "\"name\":\""
            << j.name
            << "\","
            << "\"dq\":"
            << j.dq
            << ","
            << "\"ddq\":"
            << j.ddq
            << ","
            << "\"tau_est\":"
            << j.tau_est
            << ","
            << "\"valid\":"
            << (j.valid ? "true" : "false")
            << "}";
    }

    out
        << "],"
        << "\"right\":[";

    for (std::size_t i = 0;
         i < state.right.size();
         ++i)
    {
        const auto& j =
            state.right[i];

        if (i != 0)
        {
            out << ",";
        }

        out
            << "{"
            << "\"index\":"
            << j.joint_index
            << ","
            << "\"name\":\""
            << j.name
            << "\","
            << "\"dq\":"
            << j.dq
            << ","
            << "\"ddq\":"
            << j.ddq
            << ","
            << "\"tau_est\":"
            << j.tau_est
            << ","
            << "\"valid\":"
            << (j.valid ? "true" : "false")
            << "}";
    }

    out
        << "],"

        << "\"source\":\""
        << state.source
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
