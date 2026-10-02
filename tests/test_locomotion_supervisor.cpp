#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/locomotion_supervisor.hpp"
#include "booster_t2/locomotion_supervisor_formatter.hpp"
#include "booster_t2/locomotion_watchdog.hpp"

namespace {

booster_t2::LocomotionSupervisorContext
GoodContext()
{
    booster_t2::LocomotionSupervisorContext c;

    c.enable_hardware = true;
    c.enable_commands = true;
    c.explicit_execute = true;
    c.operator_deadman = true;

    c.service_available = true;
    c.state_fresh = true;

    c.mode_query_valid = true;
    c.current_mode = 2;

    return c;
}

booster_t2::LocomotionCommand
GoodCommand()
{
    booster_t2::LocomotionCommand c;

    c.vx_mps = 0.08F;
    c.vy_mps = 0.06F;
    c.vyaw_rad_s = 0.15F;
    c.duration_ms = 1000;

    return c;
}

bool ExpectBlocked(
    const booster_t2::LocomotionSupervisor& supervisor,
    const booster_t2::LocomotionCommand& command,
    const booster_t2::LocomotionSupervisorContext& context,
    booster_t2::LocomotionSupervisorStatus expected)
{
    const auto d =
        supervisor.evaluate(
            command,
            context);

    return
        !d.authorized &&
        d.status == expected;
}

}  // namespace

int main()
{
    booster_t2::LocomotionSupervisor supervisor;

    const auto good_command =
        GoodCommand();

    const auto good_context =
        GoodContext();

    const auto authorized =
        supervisor.evaluate(
            good_command,
            good_context);

    if (
        !authorized.authorized ||
        authorized.status !=
            booster_t2::LocomotionSupervisorStatus::AUTHORIZED)
    {
        std::cerr
            << "[FAIL] valid command authorization"
            << std::endl;

        return 1;
    }

    {
        auto c = good_context;
        c.enable_hardware = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_HARDWARE_DISABLED))
        {
            std::cerr << "[FAIL] hardware gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.enable_commands = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_COMMANDS_DISABLED))
        {
            std::cerr << "[FAIL] command gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.explicit_execute = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_NO_EXPLICIT_EXECUTE))
        {
            std::cerr << "[FAIL] explicit execute gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.operator_deadman = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_DEADMAN_RELEASED))
        {
            std::cerr << "[FAIL] deadman gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.service_available = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_SERVICE_UNAVAILABLE))
        {
            std::cerr << "[FAIL] service gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.state_fresh = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_STATE_NOT_FRESH))
        {
            std::cerr << "[FAIL] freshness gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.mode_query_valid = false;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_MODE_QUERY_INVALID))
        {
            std::cerr << "[FAIL] mode query gate" << std::endl;
            return 1;
        }
    }

    {
        auto c = good_context;
        c.current_mode = 1;

        if (!ExpectBlocked(
                supervisor,
                good_command,
                c,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_NOT_WALKING))
        {
            std::cerr << "[FAIL] walking mode gate" << std::endl;
            return 1;
        }
    }

    {
        auto command = good_command;

        command.vx_mps =
            std::numeric_limits<float>::quiet_NaN();

        if (!ExpectBlocked(
                supervisor,
                command,
                good_context,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_NONFINITE))
        {
            std::cerr << "[FAIL] nonfinite gate" << std::endl;
            return 1;
        }
    }

    {
        auto command = good_command;
        command.vx_mps = 9.0F;

        if (!ExpectBlocked(
                supervisor,
                command,
                good_context,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_LIMIT))
        {
            std::cerr << "[FAIL] vx limit" << std::endl;
            return 1;
        }
    }

    {
        auto command = good_command;
        command.vy_mps = 9.0F;

        if (!ExpectBlocked(
                supervisor,
                command,
                good_context,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_LIMIT))
        {
            std::cerr << "[FAIL] vy limit" << std::endl;
            return 1;
        }
    }

    {
        auto command = good_command;
        command.vyaw_rad_s = 9.0F;

        if (!ExpectBlocked(
                supervisor,
                command,
                good_context,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_LIMIT))
        {
            std::cerr << "[FAIL] vyaw limit" << std::endl;
            return 1;
        }
    }

    {
        auto command = good_command;
        command.duration_ms = 0;

        if (!ExpectBlocked(
                supervisor,
                command,
                good_context,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_DURATION))
        {
            std::cerr << "[FAIL] zero duration" << std::endl;
            return 1;
        }
    }

    {
        auto command = good_command;
        command.duration_ms = 5000;

        if (!ExpectBlocked(
                supervisor,
                command,
                good_context,
                booster_t2::LocomotionSupervisorStatus::
                    BLOCKED_DURATION))
        {
            std::cerr << "[FAIL] excessive duration" << std::endl;
            return 1;
        }
    }

    booster_t2::LocomotionWatchdog watchdog;

    watchdog.arm(
        1000,
        500);

    if (watchdog.expired(1499))
    {
        std::cerr
            << "[FAIL] watchdog early expiration"
            << std::endl;

        return 1;
    }

    if (!watchdog.expired(1500))
    {
        std::cerr
            << "[FAIL] watchdog expiration"
            << std::endl;

        return 1;
    }

    watchdog.clear();

    if (watchdog.expired(999999))
    {
        std::cerr
            << "[FAIL] cleared watchdog"
            << std::endl;

        return 1;
    }

    booster_t2::LocomotionSupervisorFormatter formatter;

    const auto json =
        formatter.toJson(authorized);

    std::cout
        << json
        << std::endl;

    if (
        json.find("\"authorized\":true") ==
        std::string::npos)
    {
        std::cerr
            << "[FAIL] supervisor JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] valid authorization" << std::endl;
    std::cout << "[PASS] hardware gate" << std::endl;
    std::cout << "[PASS] command enable gate" << std::endl;
    std::cout << "[PASS] explicit execute gate" << std::endl;
    std::cout << "[PASS] operator deadman gate" << std::endl;
    std::cout << "[PASS] Loco service gate" << std::endl;
    std::cout << "[PASS] state freshness gate" << std::endl;
    std::cout << "[PASS] mode query gate" << std::endl;
    std::cout << "[PASS] walking mode gate" << std::endl;
    std::cout << "[PASS] non-finite rejection" << std::endl;
    std::cout << "[PASS] component limits" << std::endl;
    std::cout << "[PASS] duration limits" << std::endl;
    std::cout << "[PASS] watchdog" << std::endl;
    std::cout << "[PASS] supervisor JSON" << std::endl;
    std::cout << "[PASS] Section 17" << std::endl;

    return 0;
}
