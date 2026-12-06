#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>

#include <booster/robot/common/robot_shared.hpp>

#include "booster_t2/gamepad_axis.hpp"
#include "booster_t2/gamepad_teleop_evaluator.hpp"
#include "booster_t2/gamepad_teleop_formatter.hpp"
#include "booster_t2/gamepad_teleop_mapper.hpp"
#include "booster_t2/linux_gamepad.hpp"

namespace {

bool Near(
    float a,
    float b,
    float eps = 0.001F)
{
    return std::fabs(a - b) <= eps;
}

}  // namespace

int main()
{
    using namespace booster_t2;

    /*
     * Signed int16 normalization.
     */
    if (
        !Near(
            GamepadAxis::normalize(32767),
            1.0F) ||
        !Near(
            GamepadAxis::normalize(-32768),
            -1.0F) ||
        !Near(
            GamepadAxis::normalize(0),
            0.0F))
    {
        std::cerr
            << "[FAIL] axis normalization"
            << std::endl;

        return 1;
    }

    /*
     * Deadzone.
     */
    if (
        GamepadAxis::applyDeadzone(
            0.10F,
            0.15F) != 0.0F)
    {
        std::cerr
            << "[FAIL] center deadzone"
            << std::endl;

        return 1;
    }

    GamepadTeleopMapper mapper;

    GamepadState state;

    state.connected = true;
    state.read_ok = true;
    state.deadman_pressed = true;

    /*
     * Forward: typical stick-up is negative Y.
     */
    state.axis_vx = -1.0F;

    auto mapped =
        mapper.map(state);

    if (
        mapped.status !=
            GamepadTeleopStatus::
                MOTION_REQUEST ||
        !Near(
            mapped.command.vx_mps,
            0.08F))
    {
        std::cerr
            << "[FAIL] forward mapping"
            << std::endl;

        return 1;
    }

    /*
     * Backward.
     */
    state.axis_vx = 1.0F;

    mapped =
        mapper.map(state);

    if (
        !Near(
            mapped.command.vx_mps,
            -0.08F))
    {
        std::cerr
            << "[FAIL] backward mapping"
            << std::endl;

        return 1;
    }

    /*
     * Lateral.
     */
    state.axis_vx = 0.0F;
    state.axis_vy = 1.0F;

    mapped =
        mapper.map(state);

    if (
        !Near(
            mapped.command.vy_mps,
            0.06F))
    {
        std::cerr
            << "[FAIL] lateral mapping"
            << std::endl;

        return 1;
    }

    /*
     * Yaw.
     */
    state.axis_vy = 0.0F;
    state.axis_vyaw = 1.0F;

    mapped =
        mapper.map(state);

    if (
        !Near(
            mapped.command.vyaw_rad_s,
            0.15F))
    {
        std::cerr
            << "[FAIL] yaw mapping"
            << std::endl;

        return 1;
    }

    /*
     * Combined.
     */
    state.axis_vx = -1.0F;
    state.axis_vy = 1.0F;
    state.axis_vyaw = -1.0F;

    mapped =
        mapper.map(state);

    if (
        !Near(mapped.command.vx_mps, 0.08F) ||
        !Near(mapped.command.vy_mps, 0.06F) ||
        !Near(mapped.command.vyaw_rad_s, -0.15F))
    {
        std::cerr
            << "[FAIL] combined mapping"
            << std::endl;

        return 1;
    }

    /*
     * Deadman released -> STOP.
     */
    state.deadman_pressed = false;

    mapped =
        mapper.map(state);

    if (
        mapped.status !=
            GamepadTeleopStatus::
                STOP_REQUEST ||
        !mapped.stop_required)
    {
        std::cerr
            << "[FAIL] deadman release"
            << std::endl;

        return 1;
    }

    /*
     * Disconnect -> STOP.
     */
    state.connected = false;
    state.deadman_pressed = true;

    mapped =
        mapper.map(state);

    if (
        mapped.status !=
            GamepadTeleopStatus::
                DISCONNECTED ||
        !mapped.stop_required)
    {
        std::cerr
            << "[FAIL] disconnect stop"
            << std::endl;

        return 1;
    }

    /*
     * Read error -> STOP.
     */
    state.connected = true;
    state.read_ok = false;

    mapped =
        mapper.map(state);

    if (
        mapped.status !=
            GamepadTeleopStatus::
                READ_ERROR ||
        !mapped.stop_required)
    {
        std::cerr
            << "[FAIL] read error stop"
            << std::endl;

        return 1;
    }

    /*
     * Neutral -> STOP.
     */
    state.read_ok = true;
    state.axis_vx = 0.0F;
    state.axis_vy = 0.0F;
    state.axis_vyaw = 0.0F;

    mapped =
        mapper.map(state);

    if (
        mapped.status !=
            GamepadTeleopStatus::
                STOP_REQUEST ||
        !mapped.stop_required)
    {
        std::cerr
            << "[FAIL] neutral stop"
            << std::endl;

        return 1;
    }

    /*
     * Linux device state decoder.
     */
    LinuxGamepadState linux_state(
        4,
        8);

    linux_state.applyAxis(
        1,
        -32768);

    linux_state.applyAxis(
        0,
        32767);

    linux_state.applyAxis(
        3,
        16384);

    linux_state.applyButton(
        4,
        1);

    const auto decoded =
        linux_state.toTeleopState(
            mapper.config().mapping);

    if (
        !decoded.deadman_pressed ||
        !Near(decoded.axis_vx, -1.0F) ||
        !Near(decoded.axis_vy, 1.0F) ||
        decoded.axis_vyaw <= 0.49F)
    {
        std::cerr
            << "[FAIL] Linux js_event state decoding"
            << std::endl;

        return 1;
    }

    /*
     * Section 17 authorization.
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

    GamepadState authorized_state;

    authorized_state.connected = true;
    authorized_state.read_ok = true;
    authorized_state.deadman_pressed = true;
    authorized_state.axis_vx = -1.0F;

    mapped =
        mapper.map(
            authorized_state);

    GamepadTeleopEvaluator evaluator;

    auto decision =
        evaluator.evaluate(
            mapped,
            context);

    if (
        !decision.supervisor_evaluated ||
        !decision.motion_authorized ||
        decision.stop_required)
    {
        std::cerr
            << "[FAIL] supervisor authorization"
            << std::endl;

        return 1;
    }

    /*
     * Supervisor block must resolve to stop.
     */
    context.operator_deadman =
        false;

    decision =
        evaluator.evaluate(
            mapped,
            context);

    if (
        decision.motion_authorized ||
        !decision.stop_required ||
        decision.status !=
            GamepadTeleopStatus::
                BLOCKED_SUPERVISOR)
    {
        std::cerr
            << "[FAIL] supervisor rejection stop"
            << std::endl;

        return 1;
    }

    /*
     * Output must remain beneath Section 17 limits.
     */
    const auto& config =
        mapper.config();

    if (
        config.forward_speed_mps > 0.25F ||
        config.lateral_speed_mps > 0.25F ||
        config.yaw_rate_rad_s > 0.50F)
    {
        std::cerr
            << "[FAIL] gamepad speed exceeds Section 17 limits"
            << std::endl;

        return 1;
    }

    GamepadTeleopFormatter formatter;

    context.operator_deadman = true;

    decision =
        evaluator.evaluate(
            mapper.map(
                authorized_state),
            context);

    const auto json =
        formatter.toJson(
            decision);

    if (
        json.find(
            "\"motion_authorized\":true") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] gamepad JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout
        << "[PASS] signed int16 axis normalization"
        << std::endl;

    std::cout
        << "[PASS] center deadzone"
        << std::endl;

    std::cout
        << "[PASS] forward/back mapping"
        << std::endl;

    std::cout
        << "[PASS] lateral mapping"
        << std::endl;

    std::cout
        << "[PASS] yaw mapping"
        << std::endl;

    std::cout
        << "[PASS] combined-axis mapping"
        << std::endl;

    std::cout
        << "[PASS] deadman release -> stop"
        << std::endl;

    std::cout
        << "[PASS] disconnect -> stop"
        << std::endl;

    std::cout
        << "[PASS] read error -> stop"
        << std::endl;

    std::cout
        << "[PASS] neutral sticks -> stop"
        << std::endl;

    std::cout
        << "[PASS] Linux joystick state decoder"
        << std::endl;

    std::cout
        << "[PASS] Section 17 integration"
        << std::endl;

    std::cout
        << "[PASS] supervisor rejection -> stop"
        << std::endl;

    std::cout
        << "[PASS] Section 17 speed envelope"
        << std::endl;

    std::cout
        << "[PASS] gamepad JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 29"
        << std::endl;

    return 0;
}
