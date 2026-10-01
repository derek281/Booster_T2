#include <iostream>
#include <string>

#include "booster_t2/posture_formatter.hpp"
#include "booster_t2/posture_service.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    booster_t2::PostureCommand command =
        booster_t2::PostureCommand::ENTER_PREPARE;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--json")
        {
            json = true;
        }
        else if (arg == "--get-up")
        {
            command =
                booster_t2::PostureCommand::GET_UP;
        }
    }

    booster_t2::PostureCommandRequest request;

    request.command = command;

    /*
     * This is MOCK only.
     * Real hardware is never accessed here.
     */
    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::PostureService service;

    auto result =
        service.executeMock(request);

    booster_t2::PostureFormatter formatter;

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
        result.status ==
                booster_t2::PostureCommandStatus::SUCCESS
            ? 0
            : 1;
}
