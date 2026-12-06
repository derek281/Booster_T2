#include <iostream>
#include <string>

#include <booster/robot/common/robot_shared.hpp>

#include "booster_t2/keyboard_teleop_evaluator.hpp"
#include "booster_t2/keyboard_teleop_formatter.hpp"
#include "booster_t2/keyboard_teleop_mapper.hpp"

int main(
    int argc,
    char** argv)
{
    using namespace booster_t2;

    if (argc < 2)
    {
        std::cout
            << "Usage: "
            << argv[0]
            << " <w|s|a|d|q|e|space|esc> [--json]"
            << std::endl;

        return 1;
    }

    const std::string token =
        argv[1];

    bool json = false;

    for (
        int i = 2;
        i < argc;
        ++i)
    {
        if (
            std::string(argv[i]) ==
            "--json")
        {
            json = true;
        }
    }

    char key = '\0';

    if (token == "space")
    {
        key = ' ';
    }
    else if (token == "esc")
    {
        key = 27;
    }
    else if (token.size() == 1)
    {
        key = token[0];
    }
    else
    {
        std::cerr
            << "[FAIL] Invalid key token"
            << std::endl;

        return 1;
    }

    KeyboardTeleopMapper mapper;

    const auto event =
        mapper.map(key);

    LocomotionSupervisorContext context;

    context.enable_hardware = true;
    context.enable_commands = true;
    context.explicit_execute = true;
    context.operator_deadman = true;
    context.service_available = true;
    context.state_fresh = true;
    context.mode_query_valid = true;

    context.current_mode =
        static_cast<int>(
            booster::robot::RobotMode::kWalking);

    KeyboardTeleopEvaluator evaluator;

    const auto decision =
        evaluator.evaluate(
            event,
            context);

    KeyboardTeleopFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(
                   decision)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(
                   decision);
    }

    return
        event.action ==
            KeyboardTeleopAction::INVALID
            ? 2
            : 0;
}
