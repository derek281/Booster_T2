#include <iostream>
#include <string>

#include "booster_t2/head_control_formatter.hpp"
#include "booster_t2/head_control_service.hpp"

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

    booster_t2::HeadCommandRequest request;

    request.type =
        booster_t2::HeadCommandType::
            POSITION_WITH_TIME;

    request.pitch_rad = 0.10F;
    request.yaw_rad = 0.15F;
    request.time_millis = 1000;

    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::HeadControlService service;

    const auto result =
        service.executeMock(request);

    booster_t2::HeadControlFormatter formatter;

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
                booster_t2::HeadCommandStatus::SUCCESS
            ? 0
            : 1;
}
