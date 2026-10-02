#include <iostream>
#include <string>

#include "booster_t2/application_state_machine.hpp"
#include "booster_t2/application_state_formatter.hpp"


using namespace booster_t2;


int main()
{
    std::cout
        << "============================================================\n"
        << " BOOSTER T2 APPLICATION STATE MACHINE\n"
        << " OFFLINE / SUPERVISORY LOGIC ONLY\n"
        << "============================================================\n";


    ApplicationStateMachine machine;


    std::cout
        << ApplicationStateFormatter::FormatState(
               machine)
        << std::endl;


    const struct
    {
        ApplicationState state;

        const char* reason;
    }
    demo[] =
    {
        {
            ApplicationState::IDLE,
            "startup complete"
        },
        {
            ApplicationState::READY,
            "application ready"
        },
        {
            ApplicationState::ACTIVE,
            "task started"
        },
        {
            ApplicationState::PAUSED,
            "operator pause"
        },
        {
            ApplicationState::ACTIVE,
            "operator resume"
        },
        {
            ApplicationState::READY,
            "task completed"
        },
        {
            ApplicationState::SHUTDOWN,
            "application shutdown"
        }
    };


    for(const auto& item : demo)
    {
        const bool accepted =
            machine.TransitionTo(
                item.state,
                item.reason);


        const auto& history =
            machine.History();


        if(!history.empty())
        {
            std::cout
                << ApplicationStateFormatter::
                       FormatTransition(
                           history.back())
                << std::endl;
        }


        if(!accepted)
        {
            std::cout
                << "[FAIL] demo transition rejected"
                << std::endl;

            return 1;
        }
    }


    std::cout
        << ApplicationStateFormatter::FormatState(
               machine)
        << std::endl;


    std::cout
        << "[PASS] state machine CLI"
        << std::endl;


    return 0;
}
