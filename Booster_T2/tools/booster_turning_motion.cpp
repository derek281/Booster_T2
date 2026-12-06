#include <iostream>
#include <string>

#include "booster_t2/turning_motion_formatter.hpp"
#include "booster_t2/turning_motion_service.hpp"

int main(int argc, char** argv)
{
    booster_t2::TurningDirection direction =
        booster_t2::TurningDirection::LEFT;

    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--right")
        {
            direction =
                booster_t2::TurningDirection::RIGHT;
        }
        else if (arg == "--left")
        {
            direction =
                booster_t2::TurningDirection::LEFT;
        }
        else if (arg == "--json")
        {
            json = true;
        }
    }

    booster_t2::TurningMotionRequest request;

    request.direction = direction;

    request.yaw_rate_rad_s = 0.20F;

    request.duration_ms = 1000;

    /*
     * Mock backend only.
     */
    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::TurningMotionService service;

    const auto result =
        service.executeMock(request);

    booster_t2::TurningMotionFormatter formatter;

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
                booster_t2::TurningMotionStatus::SUCCESS
            ? 0
            : 1;
}
