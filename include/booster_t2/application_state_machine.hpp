#pragma once

#include <cstdint>
#include <string>
#include <vector>


namespace booster_t2
{


enum class ApplicationState
{
    STARTUP = 0,
    IDLE,
    READY,
    ACTIVE,
    PAUSED,
    ERROR,
    SHUTDOWN
};


struct ApplicationTransition
{
    std::uint64_t sequence = 0;

    ApplicationState from =
        ApplicationState::STARTUP;

    ApplicationState to =
        ApplicationState::STARTUP;

    bool accepted = false;

    std::string reason;
};


class ApplicationStateMachine
{

public:

    ApplicationStateMachine();


    ApplicationState State() const;


    bool TransitionTo(
        ApplicationState target,
        const std::string& reason = ""
    );


    bool Reset();


    bool IsTerminal() const;


    const std::string&
    LastReason() const;


    const std::vector<ApplicationTransition>&
    History() const;


    static bool IsTransitionAllowed(
        ApplicationState from,
        ApplicationState to
    );


    static const char*
    StateName(
        ApplicationState state
    );


private:

    void RecordTransition(
        ApplicationState from,
        ApplicationState to,
        bool accepted,
        const std::string& reason
    );


    ApplicationState state_ =
        ApplicationState::STARTUP;


    std::uint64_t transition_sequence_ =
        0;


    std::string last_reason_;


    std::vector<ApplicationTransition>
        history_;

};


}
