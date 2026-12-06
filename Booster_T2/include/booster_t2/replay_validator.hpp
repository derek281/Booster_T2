#pragma once

#include <string>

#include "booster_t2/replay_data.hpp"


namespace booster_t2
{


struct ReplayValidationResult
{
    bool valid = false;

    std::string reason;
};


class ReplayValidator
{

public:

    ReplayValidationResult Validate(
        const ReplayArtifact& artifact,
        const std::vector<ReplayFrame>& frames
    );


private:

    bool ValidateArtifact(
        const ReplayArtifact& artifact,
        std::string& reason
    );


    bool ValidateFrames(
        const std::vector<ReplayFrame>& frames,
        std::string& reason
    );


};


}
