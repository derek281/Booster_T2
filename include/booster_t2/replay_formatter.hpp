#pragma once

#include <string>

#include "booster_t2/replay_data.hpp"
#include "booster_t2/replay_engine.hpp"


namespace booster_t2
{


class ReplayFormatter
{

public:

    static std::string FormatArtifact(
        const ReplayArtifact& artifact
    );


    static std::string FormatFrame(
        const ReplayFrame& frame
    );


    static std::string FormatState(
        ReplayRuntimeState state
    );


};


}
