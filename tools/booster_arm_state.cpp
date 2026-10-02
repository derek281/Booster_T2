#include <iostream>
#include <string>

#include "booster_t2/arm_state_formatter.hpp"
#include "booster_t2/arm_state_service.hpp"
#include "booster_t2/mock_arm_state_source.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        if (
            std::string(argv[i]) ==
            "--json")
        {
            json = true;
        }
    }

    booster_t2::MockArmStateSource source;

    booster_t2::ArmStateService service;

    booster_t2::ArmState state;

    service.read(
        source,
        state);

    booster_t2::ArmStateFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(state)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(state);
    }

    return
        state.valid
            ? 0
            : 1;
}
