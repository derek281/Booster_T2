#include "booster_t2/locomotion_supervisor.hpp"

#include <cmath>

namespace booster_t2 {

const char* locomotionSupervisorStatusToString(
    LocomotionSupervisorStatus status)
{
    switch (status)
    {
        case LocomotionSupervisorStatus::UNKNOWN:
            return "UNKNOWN";

        case LocomotionSupervisorStatus::AUTHORIZED:
            return "AUTHORIZED";

        case LocomotionSupervisorStatus::BLOCKED_HARDWARE_DISABLED:
            return "BLOCKED_HARDWARE_DISABLED";

        case LocomotionSupervisorStatus::BLOCKED_COMMANDS_DISABLED:
            return "BLOCKED_COMMANDS_DISABLED";

        case LocomotionSupervisorStatus::BLOCKED_NO_EXPLICIT_EXECUTE:
            return "BLOCKED_NO_EXPLICIT_EXECUTE";

        case LocomotionSupervisorStatus::BLOCKED_DEADMAN_RELEASED:
            return "BLOCKED_DEADMAN_RELEASED";

        case LocomotionSupervisorStatus::BLOCKED_SERVICE_UNAVAILABLE:
            return "BLOCKED_SERVICE_UNAVAILABLE";

        case LocomotionSupervisorStatus::BLOCKED_STATE_NOT_FRESH:
            return "BLOCKED_STATE_NOT_FRESH";

        case LocomotionSupervisorStatus::BLOCKED_MODE_QUERY_INVALID:
            return "BLOCKED_MODE_QUERY_INVALID";

        case LocomotionSupervisorStatus::BLOCKED_NOT_WALKING:
            return "BLOCKED_NOT_WALKING";

        case LocomotionSupervisorStatus::BLOCKED_NONFINITE:
            return "BLOCKED_NONFINITE";

        case LocomotionSupervisorStatus::BLOCKED_LIMIT:
            return "BLOCKED_LIMIT";

        case LocomotionSupervisorStatus::BLOCKED_DURATION:
            return "BLOCKED_DURATION";
    }

    return "UNKNOWN";
}

LocomotionSupervisor::LocomotionSupervisor(
    const LocomotionSupervisorLimits& limits)
    : limits_(limits)
{
}

LocomotionSupervisorDecision
LocomotionSupervisor::evaluate(
    const LocomotionCommand& command,
    const LocomotionSupervisorContext& context) const
{
    LocomotionSupervisorDecision d;

    d.command = command;

    d.finite =
        std::isfinite(command.vx_mps) &&
        std::isfinite(command.vy_mps) &&
        std::isfinite(command.vyaw_rad_s);

    d.limits_ok =
        std::fabs(command.vx_mps) <=
            limits_.max_abs_vx_mps &&
        std::fabs(command.vy_mps) <=
            limits_.max_abs_vy_mps &&
        std::fabs(command.vyaw_rad_s) <=
            limits_.max_abs_vyaw_rad_s;

    d.duration_ok =
        command.duration_ms > 0 &&
        command.duration_ms <=
            limits_.max_duration_ms;

    if (!context.enable_hardware)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_HARDWARE_DISABLED;

        d.reason =
            "Hardware execution disabled";

        return d;
    }

    if (!context.enable_commands)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_COMMANDS_DISABLED;

        d.reason =
            "Command execution disabled";

        return d;
    }

    if (!context.explicit_execute)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_NO_EXPLICIT_EXECUTE;

        d.reason =
            "Explicit execution authorization missing";

        return d;
    }

    if (!context.operator_deadman)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_DEADMAN_RELEASED;

        d.reason =
            "Operator deadman not active";

        return d;
    }

    if (!context.service_available)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_SERVICE_UNAVAILABLE;

        d.reason =
            "Loco service unavailable";

        return d;
    }

    if (!context.state_fresh)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_STATE_NOT_FRESH;

        d.reason =
            "Robot state not fresh";

        return d;
    }

    if (!context.mode_query_valid)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_MODE_QUERY_INVALID;

        d.reason =
            "Robot mode query invalid";

        return d;
    }

    /*
     * RobotMode::kWalking == 2
     * verified from local Booster SDK.
     */
    constexpr int kWalkingMode = 2;

    if (context.current_mode != kWalkingMode)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_NOT_WALKING;

        d.reason =
            "Robot is not in walking mode";

        return d;
    }

    if (!d.finite)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_NONFINITE;

        d.reason =
            "Non-finite locomotion command";

        return d;
    }

    if (!d.limits_ok)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_LIMIT;

        d.reason =
            "Application locomotion limit exceeded";

        return d;
    }

    if (!d.duration_ok)
    {
        d.status =
            LocomotionSupervisorStatus::
                BLOCKED_DURATION;

        d.reason =
            "Invalid locomotion duration";

        return d;
    }

    d.authorized = true;

    d.status =
        LocomotionSupervisorStatus::AUTHORIZED;

    d.reason =
        "Locomotion command authorized";

    return d;
}

}  // namespace booster_t2
