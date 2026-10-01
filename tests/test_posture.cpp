#include <iostream>
#include <string>

#include "booster_t2/posture_formatter.hpp"
#include "booster_t2/posture_service.hpp"
#include "booster_t2/posture_store.hpp"

int main()
{
    booster_t2::PostureService service;

    /*
     * Test 1:
     * commands disabled -> must be blocked.
     */
    booster_t2::PostureCommandRequest blocked;

    blocked.command =
        booster_t2::PostureCommand::ENTER_PREPARE;

    blocked.enable_hardware = false;
    blocked.enable_commands = false;
    blocked.explicit_execute = false;

    auto blocked_result =
        service.executeMock(blocked);

    if (
        blocked_result.status !=
            booster_t2::PostureCommandStatus::BLOCKED ||
        blocked_result.command_sent)
    {
        std::cerr
            << "[FAIL] command gate"
            << std::endl;

        return 1;
    }

    /*
     * Test 2:
     * prepare command with all gates enabled.
     */
    booster_t2::PostureCommandRequest prepare;

    prepare.command =
        booster_t2::PostureCommand::ENTER_PREPARE;

    prepare.enable_hardware = true;
    prepare.enable_commands = true;
    prepare.explicit_execute = true;

    auto prepare_result =
        service.executeMock(prepare);

    if (
        prepare_result.status !=
            booster_t2::PostureCommandStatus::SUCCESS ||
        !prepare_result.command_sent ||
        prepare_result.mode_after != 1 ||
        prepare_result.body_control_after != 2)
    {
        std::cerr
            << "[FAIL] prepare command"
            << std::endl;

        return 1;
    }

    /*
     * Test 3:
     * GetUp command.
     */
    booster_t2::PostureCommandRequest get_up;

    get_up.command =
        booster_t2::PostureCommand::GET_UP;

    get_up.enable_hardware = true;
    get_up.enable_commands = true;
    get_up.explicit_execute = true;

    auto get_up_result =
        service.executeMock(get_up);

    if (
        get_up_result.status !=
            booster_t2::PostureCommandStatus::SUCCESS ||
        !get_up_result.command_sent ||
        get_up_result.body_control_after != 2)
    {
        std::cerr
            << "[FAIL] GetUp command"
            << std::endl;

        return 1;
    }

    booster_t2::PostureStore store;

    store.update(get_up_result);

    auto snapshot =
        store.snapshot();

    if (
        snapshot.command !=
        booster_t2::PostureCommand::GET_UP)
    {
        std::cerr
            << "[FAIL] posture store"
            << std::endl;

        return 1;
    }

    booster_t2::PostureFormatter formatter;

    const auto json =
        formatter.toJson(snapshot);

    std::cout
        << json
        << std::endl;

    if (
        json.find(
            "\"status\":\"SUCCESS\"")
        == std::string::npos)
    {
        std::cerr
            << "[FAIL] posture JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] command gate"
        << std::endl;

    std::cout
        << "[PASS] mock prepare command"
        << std::endl;

    std::cout
        << "[PASS] mock GetUp command"
        << std::endl;

    std::cout
        << "[PASS] posture store"
        << std::endl;

    std::cout
        << "[PASS] posture JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 12"
        << std::endl;

    return 0;
}
