#include "booster_t2/replay_engine.hpp"


namespace booster_t2
{


bool ReplayEngine::Load(
    const std::vector<ReplayFrame>& frames
)
{

    if(frames.empty())
    {
        return false;
    }


    frames_ = frames;

    current_index_ = 0;

    state_ = ReplayRuntimeState::IDLE;


    return true;

}



bool ReplayEngine::Start()
{

    if(frames_.empty())
    {
        return false;
    }


    state_ =
        ReplayRuntimeState::RUNNING;


    return true;

}



bool ReplayEngine::Stop()
{

    state_ =
        ReplayRuntimeState::IDLE;


    return true;

}



bool ReplayEngine::Step()
{

    if(state_ != ReplayRuntimeState::RUNNING)
    {
        return false;
    }


    if(current_index_ + 1 >= frames_.size())
    {
        state_ =
            ReplayRuntimeState::FINISHED;

        return true;
    }


    current_index_++;

    return true;

}



const ReplayFrame*
ReplayEngine::CurrentFrame() const
{

    if(frames_.empty())
    {
        return nullptr;
    }


    return &frames_[current_index_];

}



ReplayRuntimeState ReplayEngine::State() const
{
    return state_;
}



size_t ReplayEngine::CurrentIndex() const
{
    return current_index_;
}


}
