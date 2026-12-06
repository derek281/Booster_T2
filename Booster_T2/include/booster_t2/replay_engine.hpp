#pragma once

#include <cstddef>
#include <vector>

#include "booster_t2/replay_data.hpp"


namespace booster_t2
{


enum class ReplayRuntimeState
{
    IDLE = 0,
    RUNNING,
    FINISHED
};


class ReplayEngine
{

public:

    bool Load(
        const std::vector<ReplayFrame>& frames
    );


    bool Start();


    bool Stop();


    bool Step();


    const ReplayFrame* CurrentFrame() const;


    ReplayRuntimeState State() const;


    size_t CurrentIndex() const;


private:

    std::vector<ReplayFrame> frames_;

    size_t current_index_ = 0;

    ReplayRuntimeState state_ =
        ReplayRuntimeState::IDLE;

};


}
