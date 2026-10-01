#include <iostream>
#include <string>

#include "booster_t2/low_level_state_formatter.hpp"
#include "booster_t2/low_level_state_monitor.hpp"
#include "booster_t2/low_level_state_service.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    if (
        argc >= 2 &&
        std::string(argv[1]) == "--json")
    {
        json = true;
    }

    booster_t2::LowLevelStateService service;

    const auto state =
        service.read(
            booster_t2::StartupProfile::MOCK);

    booster_t2::LowLevelStateMonitor monitor(
        1000000000ULL);

    const auto status =
        monitor.evaluate(
            state,
            1200000000ULL);

    booster_t2::LowLevelStateFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(
                   state,
                   status)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(
                   state,
                   status);
    }

    return
        status.health ==
                booster_t2::LowLevelStateHealth::OK
            ? 0
            : 1;
}
