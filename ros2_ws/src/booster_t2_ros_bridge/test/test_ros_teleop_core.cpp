#include <chrono>
#include <iostream>
#include <limits>
#include <string>
#include <thread>

#include "booster_t2_ros_bridge/ros_teleop_core.hpp"
#include "booster_t2_ros_bridge/ros_teleop_formatter.hpp"


using namespace booster_t2_ros_bridge;


namespace
{


bool Expect(
    bool condition,
    const std::string& name
)
{
    if(condition)
    {
        std::cout
            << "[PASS] "
            << name
            << std::endl;

        return true;
    }


    std::cout
        << "[FAIL] "
        << name
        << std::endl;


    return false;
}


}


int main()
{
    int failures = 0;


    RosTeleopCore teleop(
        80);


    RosTeleopCommand command;

    command.vx =
        0.08;

    command.vy =
        0.06;

    command.vyaw =
        0.15;


    auto decision =
        teleop.AcceptCommand(
            command);


    if(
        !Expect(
            !decision.valid &&
            decision.stop_required &&
            decision.reason ==
                "DEADMAN_NOT_HELD",
            "deadman required"))
    {
        ++failures;
    }


    teleop.SetDeadman(
        true);


    decision =
        teleop.AcceptCommand(
            command);


    if(
        !Expect(
            decision.valid &&
            !decision.stop_required,
            "valid development command"))
    {
        ++failures;
    }


    if(
        !Expect(
            decision.dry_run_only,
            "dry-run only"))
    {
        ++failures;
    }


    RosTeleopCommand boundary;

    boundary.vx =
        RosTeleopCore::kMaxVx;

    boundary.vy =
        -0.50;

    boundary.vyaw =
        1.00;


    decision =
        teleop.AcceptCommand(
            boundary);


    if(
        !Expect(
            decision.valid &&
            decision.limits_ok,
            "limits accepted at exact boundary"))
    {
        ++failures;
    }


    RosTeleopCommand limit_test;

    limit_test.vx =
        RosTeleopCore::kMaxVx + 0.01;


    decision =
        teleop.AcceptCommand(
            limit_test);


    if(
        !Expect(
            !decision.valid &&
            decision.stop_required &&
            decision.reason ==
                "COMPONENT_LIMIT_REJECTED",
            "vx limit rejection"))
    {
        ++failures;
    }


    limit_test =
        RosTeleopCommand{};

    limit_test.vy =
        -0.51;


    decision =
        teleop.AcceptCommand(
            limit_test);


    if(
        !Expect(
            !decision.valid &&
            decision.stop_required,
            "vy limit rejection"))
    {
        ++failures;
    }


    limit_test =
        RosTeleopCommand{};

    limit_test.vyaw =
        1.01;


    decision =
        teleop.AcceptCommand(
            limit_test);


    if(
        !Expect(
            !decision.valid &&
            decision.stop_required,
            "vyaw limit rejection"))
    {
        ++failures;
    }


    RosTeleopCommand invalid;

    invalid.vx =
        std::numeric_limits<double>::
            quiet_NaN();


    decision =
        teleop.AcceptCommand(
            invalid);


    if(
        !Expect(
            !decision.valid &&
            decision.stop_required &&
            decision.reason ==
                "NON_FINITE_COMMAND",
            "non-finite rejection"))
    {
        ++failures;
    }


    teleop.SetExecuteRequested(
        true);


    decision =
        teleop.AcceptCommand(
            command);


    if(
        !Expect(
            decision.valid &&
            decision.execute_requested &&
            decision.dry_run_only,
            "execute request remains dry-run"))
    {
        ++failures;
    }


    teleop.SetDeadman(
        false);


    decision =
        teleop.CurrentDecision();


    if(
        !Expect(
            decision.stop_required &&
            decision.reason ==
                "DEADMAN_RELEASED",
            "deadman release stop"))
    {
        ++failures;
    }


    teleop.SetDeadman(
        true);


    teleop.AcceptCommand(
        command);


    std::this_thread::sleep_for(
        std::chrono::milliseconds(
            120));


    decision =
        teleop.EvaluateWatchdog();


    if(
        !Expect(
            decision.stop_required &&
            !decision.watchdog_ok &&
            decision.reason ==
                "WATCHDOG_TIMEOUT",
            "watchdog timeout stop"))
    {
        ++failures;
    }


    const auto json =
        RosTeleopFormatter::
            FormatDecision(
                decision);


    std::cout
        << json
        << std::endl;


    if(
        !Expect(
            json.find(
                "\"stop_required\":true") !=
                std::string::npos,
            "teleop JSON"))
    {
        ++failures;
    }


    if(failures == 0)
    {
        std::cout
            << "[PASS] Section 35 ROS 2 teleop core"
            << std::endl;

        return 0;
    }


    std::cout
        << "[FAIL] Section 35 failures="
        << failures
        << std::endl;


    return 1;
}
