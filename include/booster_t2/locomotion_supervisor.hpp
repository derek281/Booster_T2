#pragma once

#include <cstdint>
#include <string>

namespace booster_t2 {

enum class LocomotionSupervisorStatus
{
    UNKNOWN = 0,
    AUTHORIZED,
    BLOCKED_HARDWARE_DISABLED,
    BLOCKED_COMMANDS_DISABLED,
    BLOCKED_NO_EXPLICIT_EXECUTE,
    BLOCKED_DEADMAN_RELEASED,
    BLOCKED_SERVICE_UNAVAILABLE,
    BLOCKED_STATE_NOT_FRESH,
    BLOCKED_MODE_QUERY_INVALID,
    BLOCKED_NOT_WALKING,
    BLOCKED_NONFINITE,
    BLOCKED_LIMIT,
    BLOCKED_DURATION
};

const char* locomotionSupervisorStatusToString(
    LocomotionSupervisorStatus status);

struct LocomotionCommand
{
    float vx_mps = 0.0F;
    float vy_mps = 0.0F;
    float vyaw_rad_s = 0.0F;

    uint32_t duration_ms = 0;
};

struct LocomotionSupervisorContext
{
    bool enable_hardware = false;
    bool enable_commands = false;
    bool explicit_execute = false;

    bool operator_deadman = false;

    bool service_available = false;

    bool state_fresh = false;

    bool mode_query_valid = false;

    int current_mode = -1;
};

struct LocomotionSupervisorLimits
{
    /*
     * Application development-test limits.
     * NOT Booster T2 hardware limits.
     */
    float max_abs_vx_mps = 0.25F;
    float max_abs_vy_mps = 0.25F;
    float max_abs_vyaw_rad_s = 0.50F;

    uint32_t max_duration_ms = 3000;
};

struct LocomotionSupervisorDecision
{
    LocomotionSupervisorStatus status =
        LocomotionSupervisorStatus::UNKNOWN;

    bool authorized = false;

    bool finite = false;
    bool limits_ok = false;
    bool duration_ok = false;

    LocomotionCommand command;

    std::string reason;
};

class LocomotionSupervisor
{
public:
    explicit LocomotionSupervisor(
        const LocomotionSupervisorLimits& limits =
            LocomotionSupervisorLimits{});

    LocomotionSupervisorDecision evaluate(
        const LocomotionCommand& command,
        const LocomotionSupervisorContext& context) const;

private:
    LocomotionSupervisorLimits limits_;
};

}  // namespace booster_t2
