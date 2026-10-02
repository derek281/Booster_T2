#include <iostream>
#include <string>

#include "booster_t2/application_state_machine.hpp"
#include "booster_t2/application_state_formatter.hpp"


using namespace booster_t2;


namespace
{


bool Expect(
    bool condition,
    const std::string& name
)
{
    if(condition)
    {
        std::cout
            << "[PASS] "
            << name
            << std::endl;

        return true;
    }


    std::cout
        << "[FAIL] "
        << name
        << std::endl;


    return false;
}


}


int main()
{
    int failures = 0;


    ApplicationStateMachine machine;


    if(
        !Expect(
            machine.State() ==
                ApplicationState::STARTUP,
            "initial STARTUP state"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::IDLE,
                "startup complete"),
            "STARTUP -> IDLE"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::READY,
                "application ready"),
            "IDLE -> READY"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::ACTIVE,
                "task started"),
            "READY -> ACTIVE"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::PAUSED,
                "operator pause"),
            "ACTIVE -> PAUSED"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::ACTIVE,
                "operator resume"),
            "PAUSED -> ACTIVE"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::READY,
                "task completed"),
            "ACTIVE -> READY"))
    {
        ++failures;
    }


    /*
     * READY -> PAUSED is intentionally invalid.
     */
    if(
        !Expect(
            !machine.TransitionTo(
                ApplicationState::PAUSED,
                "invalid transition test"),
            "invalid transition rejected"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.State() ==
                ApplicationState::READY,
            "state unchanged after rejection"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::ERROR,
                "simulated application error"),
            "READY -> ERROR"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::IDLE,
                "error cleared"),
            "ERROR -> IDLE"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.TransitionTo(
                ApplicationState::SHUTDOWN,
                "application shutdown"),
            "IDLE -> SHUTDOWN"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.IsTerminal(),
            "SHUTDOWN terminal"))
    {
        ++failures;
    }


    if(
        !Expect(
            !machine.TransitionTo(
                ApplicationState::IDLE,
                "must reject transition from shutdown"),
            "transition from SHUTDOWN rejected"))
    {
        ++failures;
    }


    if(
        !Expect(
            !machine.History().empty(),
            "transition history"))
    {
        ++failures;
    }


    const std::string json =
        ApplicationStateFormatter::FormatState(
            machine);


    std::cout
        << json
        << std::endl;


    if(
        !Expect(
            json.find(
                "\"state\":\"SHUTDOWN\"") !=
                std::string::npos,
            "state JSON"))
    {
        ++failures;
    }


    if(
        !Expect(
            json.find(
                "\"terminal\":true") !=
                std::string::npos,
            "terminal JSON"))
    {
        ++failures;
    }


    /*
     * Reset is deliberately an explicit local application reset,
     * not a robot command.
     */
    if(
        !Expect(
            machine.Reset(),
            "application reset"))
    {
        ++failures;
    }


    if(
        !Expect(
            machine.State() ==
                ApplicationState::STARTUP,
            "reset -> STARTUP"))
    {
        ++failures;
    }


    if(failures == 0)
    {
        std::cout
            << "[PASS] Section 32 application state machine"
            << std::endl;

        return 0;
    }


    std::cout
        << "[FAIL] Section 32 failures="
        << failures
        << std::endl;


    return 1;
}
