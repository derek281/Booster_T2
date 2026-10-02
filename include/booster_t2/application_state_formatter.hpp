#pragma once

#include <string>

#include "booster_t2/application_state_machine.hpp"


namespace booster_t2
{


class ApplicationStateFormatter
{

public:

    static std::string FormatState(
        const ApplicationStateMachine& machine
    );


    static std::string FormatTransition(
        const ApplicationTransition& transition
    );


};


}
