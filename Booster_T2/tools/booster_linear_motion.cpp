#include <cstdlib>
#include <iostream>
#include <string>

#include "booster_t2/linear_motion_formatter.hpp"
#include "booster_t2/linear_motion_service.hpp"

int main(int argc, char** argv)
{
    booster_t2::LinearMotionDirection direction =
        booster_t2::LinearMotionDirection::FORWARD;

    float speed = 0.10F;

    uint32_t duration_ms = 1000;

    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--backward")
        {
            direction =
                booster_t2::LinearMotionDirection::BACKWARD;
        }
        else if (arg == "--forward")
        {
            direction =
                booster_t2::LinearMotionDirection::FORWARD;
        }
        else if (arg == "--json")
        {
            json = true;
        }
    }

    booster_t2::LinearMotionRequest request;

    request.direction = direction;
    request.speed_mps = speed;
    request.duration_ms = duration_ms;

    /*
     * MOCK backend only.
     */
    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::LinearMotionService service;

    auto result =
        service.executeMock(request);

    booster_t2::LinearMotionFormatter formatter;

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
                booster_t2::LinearMotionStatus::SUCCESS
            ? 0
            : 1;
}
