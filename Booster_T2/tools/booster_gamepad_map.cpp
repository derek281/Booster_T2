#include <iostream>
#include <string>

#include <booster/robot/common/robot_shared.hpp>

#include "booster_t2/gamepad_teleop_evaluator.hpp"
#include "booster_t2/gamepad_teleop_formatter.hpp"
#include "booster_t2/gamepad_teleop_mapper.hpp"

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
            << " <forward|backward|left|right|yaw-left|yaw-right|combined|neutral|deadman-off|disconnect|read-error> [--json]"
            << std::endl;

        return 1;
    }

    const std::string scenario =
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

    GamepadState state;

    state.connected = true;
    state.read_ok = true;
    state.deadman_pressed = true;

    if (scenario == "forward")
    {
        state.axis_vx = -1.0F;
    }
    else if (scenario == "backward")
    {
        state.axis_vx = 1.0F;
    }
    else if (scenario == "left")
    {
        state.axis_vy = 1.0F;
    }
    else if (scenario == "right")
    {
        state.axis_vy = -1.0F;
    }
    else if (scenario == "yaw-left")
    {
        state.axis_vyaw = 1.0F;
    }
    else if (scenario == "yaw-right")
    {
        state.axis_vyaw = -1.0F;
    }
    else if (scenario == "combined")
    {
        state.axis_vx = -1.0F;
        state.axis_vy = 1.0F;
        state.axis_vyaw = 1.0F;
    }
    else if (scenario == "neutral")
    {
    }
    else if (scenario == "deadman-off")
    {
        state.deadman_pressed = false;
    }
    else if (scenario == "disconnect")
    {
        state.connected = false;
    }
    else if (scenario == "read-error")
    {
        state.read_ok = false;
    }
    else
    {
        std::cerr
            << "[FAIL] Unknown scenario"
            << std::endl;

        return 1;
    }

    GamepadTeleopMapper mapper;

    auto mapped =
        mapper.map(state);

    LocomotionSupervisorContext context;

    context.enable_hardware = true;
    context.enable_commands = true;
    context.explicit_execute = true;
    context.operator_deadman =
        state.deadman_pressed;

    context.service_available = true;
    context.state_fresh = true;
    context.mode_query_valid = true;

    context.current_mode =
        static_cast<int>(
            booster::robot::RobotMode::kWalking);

    GamepadTeleopEvaluator evaluator;

    const auto decision =
        evaluator.evaluate(
            mapped,
            context);

    GamepadTeleopFormatter formatter;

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

    return 0;
}
