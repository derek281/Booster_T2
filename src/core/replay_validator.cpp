#include "booster_t2/replay_validator.hpp"


namespace booster_t2
{


ReplayValidationResult
ReplayValidator::Validate(
    const ReplayArtifact& artifact,
    const std::vector<ReplayFrame>& frames
)
{
    ReplayValidationResult result;

    if(
        !ValidateArtifact(
            artifact,
            result.reason))
    {
        return result;
    }

    if(
        !ValidateFrames(
            frames,
            result.reason))
    {
        return result;
    }

    result.valid = true;

    result.reason = "VALID";

    return result;
}


bool
ReplayValidator::ValidateArtifact(
    const ReplayArtifact& artifact,
    std::string& reason
)
{
    if(
        artifact.timestamp_start >
        artifact.timestamp_end)
    {
        reason =
            "invalid timestamp range";

        return false;
    }

    /*
     * session_id and robot_id are optional because the
     * Section 30 JSONL schema does not contain them.
     */

    return true;
}


bool
ReplayValidator::ValidateFrames(
    const std::vector<ReplayFrame>& frames,
    std::string& reason
)
{
    if(frames.empty())
    {
        reason =
            "empty replay";

        return false;
    }

    std::uint64_t previous_timestamp =
        frames.front().timestamp;

    std::uint64_t previous_sequence =
        frames.front().sequence;

    for(
        std::size_t i = 0;
        i < frames.size();
        ++i)
    {
        const auto& frame =
            frames[i];

        if(frame.timestamp == 0)
        {
            reason =
                "zero timestamp";

            return false;
        }

        if(frame.source.empty())
        {
            reason =
                "empty source";

            return false;
        }

        if(
            frame.payload.size() < 2 ||
            frame.payload.front() != '{' ||
            frame.payload.back() != '}')
        {
            reason =
                "invalid payload object";

            return false;
        }

        if(i > 0)
        {
            if(
                frame.timestamp <
                previous_timestamp)
            {
                reason =
                    "timestamp order error";

                return false;
            }

            if(
                frame.sequence <=
                previous_sequence)
            {
                reason =
                    "sequence order error";

                return false;
            }
        }

        previous_timestamp =
            frame.timestamp;

        previous_sequence =
            frame.sequence;
    }

    return true;
}


}
