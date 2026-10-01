#include <iostream>
#include <string>

#include "booster_t2/mode_status_formatter.hpp"
#include "booster_t2/mode_status_service.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    if (
        argc >= 2 &&
        std::string(argv[1]) == "--json")
    {
        json = true;
    }

    booster_t2::ModeStatusService service;

    auto result =
        service.query(
            booster_t2::StartupProfile::MOCK);

    booster_t2::ModeStatusFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(result)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(result);
    }

    return
        result.query_state ==
                booster_t2::ModeStatusQueryState::OK
            ? 0
            : 1;
}
