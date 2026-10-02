#include "booster_t2/replay_formatter.hpp"

#include <sstream>


namespace booster_t2
{


std::string
ReplayFormatter::FormatArtifact(
    const ReplayArtifact& artifact
)
{
    std::ostringstream out;

    out
        << "{"
        << "\"file\":\""
        << artifact.replay_file_path
        << "\","
        << "\"frames\":"
        << artifact.frame_count
        << ","
        << "\"timestamp_start\":"
        << artifact.timestamp_start
        << ","
        << "\"timestamp_end\":"
        << artifact.timestamp_end
        << "}";

    return out.str();
}


std::string
ReplayFormatter::FormatFrame(
    const ReplayFrame& frame
)
{
    std::ostringstream out;

    out
        << "{"
        << "\"sequence\":"
        << frame.sequence
        << ","
        << "\"timestamp_ns\":"
        << frame.timestamp
        << ","
        << "\"source\":\""
        << frame.source
        << "\","
        << "\"channel\":\""
        << ReplayChannelName(
               frame.channel)
        << "\","
        << "\"payload\":"
        << frame.payload
        << "}";

    return out.str();
}


std::string
ReplayFormatter::FormatState(
    ReplayRuntimeState state
)
{
    switch(state)
    {
        case ReplayRuntimeState::IDLE:
            return "IDLE";

        case ReplayRuntimeState::RUNNING:
            return "RUNNING";

        case ReplayRuntimeState::FINISHED:
            return "FINISHED";
    }

    return "UNKNOWN";
}


}
