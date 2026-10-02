#pragma once

#include <string>
#include <vector>

#include "booster_t2/replay_data.hpp"


namespace booster_t2
{


class ReplayLoader
{

public:

    bool Load(
        const std::string& file_path
    );


    bool IsLoaded() const;


    const ReplayArtifact& Artifact() const;


    const std::vector<ReplayFrame>& Frames() const;


private:

    bool loaded_ = false;


    ReplayArtifact artifact_;


    std::vector<ReplayFrame> frames_;

};


}
