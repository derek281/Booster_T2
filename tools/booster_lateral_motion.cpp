#include <iostream>
#include <string>

#include "booster_t2/lateral_motion_formatter.hpp"
#include "booster_t2/lateral_motion_service.hpp"

int main(int argc, char** argv)
{
    booster_t2::LateralDirection direction =
        booster_t2::LateralDirection::LEFT;

    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--right")
        {
            direction =
                booster_t2::LateralDirection::RIGHT;
        }
        else if (arg == "--left")
        {
            direction =
                booster_t2::LateralDirection::LEFT;
        }
        else if (arg == "--json")
        {
            json = true;
        }
    }

    booster_t2::LateralMotionRequest request;

    request.direction = direction;
    request.speed_mps = 0.10F;
    request.duration_ms = 1000;

    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::LateralMotionService service;

    const auto result =
        service.executeMock(request);

    booster_t2::LateralMotionFormatter formatter;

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
                booster_t2::LateralMotionStatus::SUCCESS
            ? 0
            : 1;
}
