#include "booster_t2/application_state_machine.hpp"


namespace booster_t2
{


ApplicationStateMachine::
ApplicationStateMachine()
{
    last_reason_ =
        "INITIALIZED";
}


ApplicationState
ApplicationStateMachine::State() const
{
    return state_;
}


bool
ApplicationStateMachine::TransitionTo(
    ApplicationState target,
    const std::string& reason
)
{
    const ApplicationState previous =
        state_;


    if(previous == target)
    {
        const std::string message =
            reason.empty()
                ? "STATE_UNCHANGED"
                : reason;

        last_reason_ =
            message;

        RecordTransition(
            previous,
            target,
            true,
            message);

        return true;
    }


    if(
        !IsTransitionAllowed(
            previous,
            target))
    {
        const std::string message =
            reason.empty()
                ? "TRANSITION_NOT_ALLOWED"
                : reason;

        last_reason_ =
            message;

        RecordTransition(
            previous,
            target,
            false,
            message);

        return false;
    }


    state_ =
        target;


    const std::string message =
        reason.empty()
            ? "TRANSITION_ACCEPTED"
            : reason;


    last_reason_ =
        message;


    RecordTransition(
        previous,
        target,
        true,
        message);


    return true;
}


bool
ApplicationStateMachine::Reset()
{
    const ApplicationState previous =
        state_;


    state_ =
        ApplicationState::STARTUP;


    last_reason_ =
        "RESET";


    RecordTransition(
        previous,
        ApplicationState::STARTUP,
        true,
        last_reason_);


    return true;
}


bool
ApplicationStateMachine::IsTerminal() const
{
    return
        state_ ==
        ApplicationState::SHUTDOWN;
}


const std::string&
ApplicationStateMachine::LastReason() const
{
    return last_reason_;
}


const std::vector<ApplicationTransition>&
ApplicationStateMachine::History() const
{
    return history_;
}


bool
ApplicationStateMachine::IsTransitionAllowed(
    ApplicationState from,
    ApplicationState to
)
{
    switch(from)
    {
        case ApplicationState::STARTUP:

            return
                to == ApplicationState::IDLE ||
                to == ApplicationState::ERROR ||
                to == ApplicationState::SHUTDOWN;


        case ApplicationState::IDLE:

            return
                to == ApplicationState::READY ||
                to == ApplicationState::ERROR ||
                to == ApplicationState::SHUTDOWN;


        case ApplicationState::READY:

            return
                to == ApplicationState::IDLE ||
                to == ApplicationState::ACTIVE ||
                to == ApplicationState::ERROR ||
                to == ApplicationState::SHUTDOWN;


        case ApplicationState::ACTIVE:

            return
                to == ApplicationState::READY ||
                to == ApplicationState::PAUSED ||
                to == ApplicationState::ERROR ||
                to == ApplicationState::SHUTDOWN;


        case ApplicationState::PAUSED:

            return
                to == ApplicationState::ACTIVE ||
                to == ApplicationState::READY ||
                to == ApplicationState::IDLE ||
                to == ApplicationState::ERROR ||
                to == ApplicationState::SHUTDOWN;


        case ApplicationState::ERROR:

            return
                to == ApplicationState::IDLE ||
                to == ApplicationState::SHUTDOWN;


        case ApplicationState::SHUTDOWN:

            return false;
    }


    return false;
}


const char*
ApplicationStateMachine::StateName(
    ApplicationState state
)
{
    switch(state)
    {
        case ApplicationState::STARTUP:
            return "STARTUP";

        case ApplicationState::IDLE:
            return "IDLE";

        case ApplicationState::READY:
            return "READY";

        case ApplicationState::ACTIVE:
            return "ACTIVE";

        case ApplicationState::PAUSED:
            return "PAUSED";

        case ApplicationState::ERROR:
            return "ERROR";

        case ApplicationState::SHUTDOWN:
            return "SHUTDOWN";
    }


    return "UNKNOWN";
}


void
ApplicationStateMachine::RecordTransition(
    ApplicationState from,
    ApplicationState to,
    bool accepted,
    const std::string& reason
)
{
    ApplicationTransition transition;


    transition.sequence =
        ++transition_sequence_;


    transition.from =
        from;


    transition.to =
        to;


    transition.accepted =
        accepted;


    transition.reason =
        reason;


    history_.push_back(
        transition);
}


}
