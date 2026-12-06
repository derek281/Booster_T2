#include <iostream>
#include <string>

#include "booster_t2/locomotion_supervisor.hpp"
#include "booster_t2/locomotion_supervisor_formatter.hpp"

int main(int argc, char** argv)
{
    bool block_deadman = false;
    bool block_mode = false;
    bool block_freshness = false;
    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--deadman-off")
        {
            block_deadman = true;
        }
        else if (arg == "--not-walking")
        {
            block_mode = true;
        }
        else if (arg == "--stale")
        {
            block_freshness = true;
        }
        else if (arg == "--json")
        {
            json = true;
        }
    }

    booster_t2::LocomotionCommand command;

    command.vx_mps = 0.08F;
    command.vy_mps = 0.06F;
    command.vyaw_rad_s = 0.15F;
    command.duration_ms = 1000;

    booster_t2::LocomotionSupervisorContext context;

    context.enable_hardware = true;
    context.enable_commands = true;
    context.explicit_execute = true;

    context.operator_deadman =
        !block_deadman;

    context.service_available = true;

    context.state_fresh =
        !block_freshness;

    context.mode_query_valid = true;

    context.current_mode =
        block_mode
            ? 1
            : 2;

    booster_t2::LocomotionSupervisor supervisor;

    const auto decision =
        supervisor.evaluate(
            command,
            context);

    booster_t2::LocomotionSupervisorFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(decision)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(decision);
    }

    return
        decision.authorized
            ? 0
            : 2;
}
