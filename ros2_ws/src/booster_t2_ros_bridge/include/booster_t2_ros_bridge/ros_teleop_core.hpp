#pragma once

#include <chrono>
#include <cstdint>
#include <string>


namespace booster_t2_ros_bridge
{


struct RosTeleopCommand
{
    double vx = 0.0;

    double vy = 0.0;

    double vyaw = 0.0;
};


struct RosTeleopDecision
{
    bool valid = false;

    bool deadman = false;

    bool execute_requested = false;

    bool watchdog_ok = false;

    bool limits_ok = false;

    bool finite = false;

    bool stop_required = true;

    bool dry_run_only = true;

    RosTeleopCommand command;

    std::string reason;
};


class RosTeleopCore
{

public:

    static constexpr double kMaxVx =
        0.25;

    static constexpr double kMaxVy =
        0.25;

    static constexpr double kMaxVyaw =
        0.50;


    explicit RosTeleopCore(
        std::uint32_t watchdog_ms = 500
    );


    void SetDeadman(
        bool enabled
    );


    void SetExecuteRequested(
        bool enabled
    );


    RosTeleopDecision AcceptCommand(
        const RosTeleopCommand& command
    );


    RosTeleopDecision EvaluateWatchdog();


    RosTeleopDecision CurrentDecision() const;


    bool Deadman() const;


    bool ExecuteRequested() const;


    std::uint32_t WatchdogMs() const;


    static bool IsFinite(
        const RosTeleopCommand& command
    );


    static bool IsWithinLimits(
        const RosTeleopCommand& command
    );


private:

    RosTeleopDecision MakeStopDecision(
        const std::string& reason,
        bool watchdog_ok
    ) const;


    std::uint32_t watchdog_ms_ =
        500;


    bool deadman_ =
        false;


    bool execute_requested_ =
        false;


    bool has_command_ =
        false;


    std::chrono::steady_clock::time_point
        last_command_time_;


    RosTeleopDecision
        current_decision_;

};


}
