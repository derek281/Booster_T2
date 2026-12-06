#include "booster_t2_ros_bridge/ros_teleop_core.hpp"

#include <cmath>


namespace booster_t2_ros_bridge
{


RosTeleopCore::RosTeleopCore(
    std::uint32_t watchdog_ms
)
    : watchdog_ms_(
          watchdog_ms == 0
              ? 1
              : watchdog_ms)
{
    current_decision_ =
        MakeStopDecision(
            "NO_COMMAND",
            false);
}


void
RosTeleopCore::SetDeadman(
    bool enabled
)
{
    deadman_ =
        enabled;


    if(!deadman_)
    {
        current_decision_ =
            MakeStopDecision(
                "DEADMAN_RELEASED",
                true);
    }
}


void
RosTeleopCore::SetExecuteRequested(
    bool enabled
)
{
    execute_requested_ =
        enabled;


    current_decision_.execute_requested =
        execute_requested_;
}


RosTeleopDecision
RosTeleopCore::AcceptCommand(
    const RosTeleopCommand& command
)
{
    last_command_time_ =
        std::chrono::steady_clock::now();


    has_command_ =
        true;


    RosTeleopDecision decision;

    decision.deadman =
        deadman_;

    decision.execute_requested =
        execute_requested_;

    decision.watchdog_ok =
        true;

    decision.command =
        command;

    decision.dry_run_only =
        true;


    decision.finite =
        IsFinite(
            command);


    if(!decision.finite)
    {
        decision.valid =
            false;

        decision.limits_ok =
            false;

        decision.stop_required =
            true;

        decision.command =
            RosTeleopCommand{};

        decision.reason =
            "NON_FINITE_COMMAND";

        current_decision_ =
            decision;

        return current_decision_;
    }


    decision.limits_ok =
        IsWithinLimits(
            command);


    if(!decision.limits_ok)
    {
        decision.valid =
            false;

        decision.stop_required =
            true;

        decision.command =
            RosTeleopCommand{};

        decision.reason =
            "COMPONENT_LIMIT_REJECTED";

        current_decision_ =
            decision;

        return current_decision_;
    }


    if(!deadman_)
    {
        current_decision_ =
            MakeStopDecision(
                "DEADMAN_NOT_HELD",
                true);

        return current_decision_;
    }


    decision.valid =
        true;

    decision.stop_required =
        false;

    decision.reason =
        execute_requested_
            ? "VALID_EXECUTION_REQUEST_DRY_RUN"
            : "VALID_DRY_RUN";


    current_decision_ =
        decision;


    return current_decision_;
}


RosTeleopDecision
RosTeleopCore::EvaluateWatchdog()
{
    if(!has_command_)
    {
        current_decision_ =
            MakeStopDecision(
                "NO_COMMAND",
                false);

        return current_decision_;
    }


    const auto now =
        std::chrono::steady_clock::now();


    const auto elapsed =
        std::chrono::duration_cast<
            std::chrono::milliseconds>(
                now -
                last_command_time_);


    if(
        elapsed.count() >
        static_cast<std::int64_t>(
            watchdog_ms_))
    {
        current_decision_ =
            MakeStopDecision(
                "WATCHDOG_TIMEOUT",
                false);

        return current_decision_;
    }


    current_decision_.watchdog_ok =
        true;


    return current_decision_;
}


RosTeleopDecision
RosTeleopCore::CurrentDecision() const
{
    return current_decision_;
}


bool
RosTeleopCore::Deadman() const
{
    return deadman_;
}


bool
RosTeleopCore::ExecuteRequested() const
{
    return execute_requested_;
}


std::uint32_t
RosTeleopCore::WatchdogMs() const
{
    return watchdog_ms_;
}


bool
RosTeleopCore::IsFinite(
    const RosTeleopCommand& command
)
{
    return
        std::isfinite(command.vx) &&
        std::isfinite(command.vy) &&
        std::isfinite(command.vyaw);
}


bool
RosTeleopCore::IsWithinLimits(
    const RosTeleopCommand& command
)
{
    return
        std::abs(command.vx) <=
            kMaxVx &&
        std::abs(command.vy) <=
            kMaxVy &&
        std::abs(command.vyaw) <=
            kMaxVyaw;
}


RosTeleopDecision
RosTeleopCore::MakeStopDecision(
    const std::string& reason,
    bool watchdog_ok
) const
{
    RosTeleopDecision decision;


    decision.valid =
        false;

    decision.deadman =
        deadman_;

    decision.execute_requested =
        execute_requested_;

    decision.watchdog_ok =
        watchdog_ok;

    decision.limits_ok =
        true;

    decision.finite =
        true;

    decision.stop_required =
        true;

    decision.dry_run_only =
        true;

    decision.command =
        RosTeleopCommand{};

    decision.reason =
        reason;


    return decision;
}


}
