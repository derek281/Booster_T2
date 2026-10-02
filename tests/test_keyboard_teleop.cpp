#include <cmath>
#include <iostream>
#include <string>

#include <booster/robot/common/robot_shared.hpp>

#include "booster_t2/keyboard_teleop_evaluator.hpp"
#include "booster_t2/keyboard_teleop_formatter.hpp"
#include "booster_t2/keyboard_teleop_mapper.hpp"

namespace {

bool Near(
    float a,
    float b)
{
    return
        std::fabs(a - b) <
        0.0001F;
}

}  // namespace

int main()
{
    using namespace booster_t2;

    KeyboardTeleopMapper mapper;

    /*
     * Existing Section 16/17 validated development values.
     */
    const auto w =
        mapper.map('w');

    if (
        w.action !=
            KeyboardTeleopAction::MOVE ||
        !Near(w.command.vx_mps, 0.08F) ||
        !Near(w.command.vy_mps, 0.0F) ||
        !Near(w.command.vyaw_rad_s, 0.0F) ||
        w.command.duration_ms != 1000)
    {
        std::cerr
            << "[FAIL] W forward mapping"
            << std::endl;

        return 1;
    }

    const auto s =
        mapper.map('s');

    if (
        !Near(s.command.vx_mps, -0.08F))
    {
        std::cerr
            << "[FAIL] S backward mapping"
            << std::endl;

        return 1;
    }

    const auto a =
        mapper.map('a');

    if (
        !Near(a.command.vy_mps, 0.06F))
    {
        std::cerr
            << "[FAIL] A left mapping"
            << std::endl;

        return 1;
    }

    const auto d =
        mapper.map('d');

    if (
        !Near(d.command.vy_mps, -0.06F))
    {
        std::cerr
            << "[FAIL] D right mapping"
            << std::endl;

        return 1;
    }

    const auto q =
        mapper.map('q');

    if (
        !Near(q.command.vyaw_rad_s, 0.15F))
    {
        std::cerr
            << "[FAIL] Q positive yaw mapping"
            << std::endl;

        return 1;
    }

    const auto e =
        mapper.map('e');

    if (
        !Near(e.command.vyaw_rad_s, -0.15F))
    {
        std::cerr
            << "[FAIL] E negative yaw mapping"
            << std::endl;

        return 1;
    }

    /*
     * Uppercase should map identically.
     */
    const auto W =
        mapper.map('W');

    if (
        !Near(W.command.vx_mps, 0.08F))
    {
        std::cerr
            << "[FAIL] uppercase mapping"
            << std::endl;

        return 1;
    }

    /*
     * Stop.
     */
    const auto stop =
        mapper.map(' ');

    if (
        stop.action !=
            KeyboardTeleopAction::STOP ||
        !stop.stop_requested ||
        stop.command.vx_mps != 0.0F ||
        stop.command.vy_mps != 0.0F ||
        stop.command.vyaw_rad_s != 0.0F)
    {
        std::cerr
            << "[FAIL] SPACE stop mapping"
            << std::endl;

        return 1;
    }

    /*
     * Quit must also require stop.
     */
    const auto quit =
        mapper.map(27);

    if (
        quit.action !=
            KeyboardTeleopAction::QUIT ||
        !quit.stop_requested ||
        !quit.quit_requested)
    {
        std::cerr
            << "[FAIL] ESC quit mapping"
            << std::endl;

        return 1;
    }

    /*
     * Unmapped key.
     */
    const auto invalid =
        mapper.map('z');

    if (
        invalid.action !=
            KeyboardTeleopAction::INVALID)
    {
        std::cerr
            << "[FAIL] invalid key handling"
            << std::endl;

        return 1;
    }

    /*
     * Fully authorized Section 17 context.
     */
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

    auto decision =
        evaluator.evaluate(
            w,
            context);

    if (
        !decision.supervisor_evaluated ||
        !decision.motion_authorized ||
        decision.stop_required)
    {
        std::cerr
            << "[FAIL] supervisor authorized key"
            << std::endl;

        return 1;
    }

    /*
     * Deadman release must block motion and request stop.
     */
    auto blocked_context =
        context;

    blocked_context.operator_deadman =
        false;

    decision =
        evaluator.evaluate(
            w,
            blocked_context);

    if (
        decision.motion_authorized ||
        !decision.stop_required)
    {
        std::cerr
            << "[FAIL] deadman block"
            << std::endl;

        return 1;
    }

    /*
     * SPACE should request stop even without motion authorization.
     */
    decision =
        evaluator.evaluate(
            stop,
            blocked_context);

    if (
        decision.supervisor_evaluated ||
        !decision.stop_required)
    {
        std::cerr
            << "[FAIL] stop bypass semantics"
            << std::endl;

        return 1;
    }

    /*
     * ESC also guarantees stop intent.
     */
    decision =
        evaluator.evaluate(
            quit,
            blocked_context);

    if (
        !decision.stop_required ||
        !decision.quit_requested)
    {
        std::cerr
            << "[FAIL] quit stop semantics"
            << std::endl;

        return 1;
    }

    KeyboardTeleopFormatter formatter;

    const auto authorized =
        evaluator.evaluate(
            w,
            context);

    const auto json =
        formatter.toJson(
            authorized);

    if (
        json.find(
            "\"motion_authorized\":true") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] keyboard JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout
        << "[PASS] W/S forward backward mapping"
        << std::endl;

    std::cout
        << "[PASS] A/D lateral mapping"
        << std::endl;

    std::cout
        << "[PASS] Q/E yaw mapping"
        << std::endl;

    std::cout
        << "[PASS] uppercase mapping"
        << std::endl;

    std::cout
        << "[PASS] SPACE zero-stop mapping"
        << std::endl;

    std::cout
        << "[PASS] ESC quit-stop mapping"
        << std::endl;

    std::cout
        << "[PASS] invalid key ignored"
        << std::endl;

    std::cout
        << "[PASS] Section 17 supervisor integration"
        << std::endl;

    std::cout
        << "[PASS] deadman rejection resolves to stop"
        << std::endl;

    std::cout
        << "[PASS] keyboard teleop JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 28"
        << std::endl;

    return 0;
}
