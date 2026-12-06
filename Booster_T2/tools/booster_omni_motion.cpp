#include <iostream>
#include <string>

#include "booster_t2/omni_motion_formatter.hpp"
#include "booster_t2/omni_motion_service.hpp"

int main(int argc, char** argv)
{
    bool reverse = false;
    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--reverse")
        {
            reverse = true;
        }
        else if (arg == "--json")
        {
            json = true;
        }
    }

    const float sign =
        reverse
            ? -1.0F
            : 1.0F;

    booster_t2::OmniMotionRequest request;

    request.vx_mps =
        sign * 0.08F;

    request.vy_mps =
        sign * 0.06F;

    request.vyaw_rad_s =
        sign * 0.15F;

    request.duration_ms =
        1000;

    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::OmniMotionService service;

    const auto result =
        service.executeMock(request);

    booster_t2::OmniMotionFormatter formatter;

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
                booster_t2::OmniMotionStatus::SUCCESS
            ? 0
            : 1;
}
