#include <iostream>
#include <string>

#include "booster_t2/gripper_formatter.hpp"
#include "booster_t2/gripper_service.hpp"
#include "booster_t2/gripper_store.hpp"
#include "booster_t2/gripper_validator.hpp"
#include "booster_t2/mock_gripper_controller.hpp"

int main()
{
    booster_t2::GripperValidator validator;

    booster_t2::GripperCommand valid;

    valid.side =
        booster_t2::GripperSide::RIGHT;

    valid.mode =
        booster_t2::GripperMode::POSITION;

    valid.position = 500;
    valid.force = 200;
    valid.speed = 200;

    if (!validator.valid(valid))
    {
        std::cerr
            << "[FAIL] valid parameter set"
            << std::endl;

        return 1;
    }

    auto bad_position = valid;
    bad_position.position = 1001;

    if (validator.valid(bad_position))
    {
        std::cerr
            << "[FAIL] position limit"
            << std::endl;

        return 1;
    }

    auto bad_force = valid;
    bad_force.force = 49;

    if (validator.valid(bad_force))
    {
        std::cerr
            << "[FAIL] force limit"
            << std::endl;

        return 1;
    }

    auto bad_speed = valid;
    bad_speed.speed = 0;

    if (validator.valid(bad_speed))
    {
        std::cerr
            << "[FAIL] speed limit"
            << std::endl;

        return 1;
    }

    booster_t2::GripperRequest request;

    request.command = valid;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;
    request.service_available = true;
    request.hand_catalog_available = true;
    request.compatible_gripper_confirmed = true;
    request.mode_query_valid = true;
    request.damping_mode = false;

    booster_t2::MockGripperController controller;
    booster_t2::GripperService service;

    const auto result =
        service.execute(
            controller,
            request);

    if (
        result.status !=
            booster_t2::GripperStatus::SUCCESS ||
        !result.sent)
    {
        std::cerr
            << "[FAIL] mock ControlGripper"
            << std::endl;

        return 1;
    }

    auto damping = request;
    damping.damping_mode = true;

    const auto damping_result =
        service.execute(
            controller,
            damping);

    if (
        damping_result.status !=
        booster_t2::GripperStatus::DAMPING_MODE)
    {
        std::cerr
            << "[FAIL] damping block"
            << std::endl;

        return 1;
    }

    auto missing = request;
    missing.compatible_gripper_confirmed = false;

    const auto missing_result =
        service.execute(
            controller,
            missing);

    if (
        missing_result.status !=
        booster_t2::GripperStatus::
            HARDWARE_UNAVAILABLE)
    {
        std::cerr
            << "[FAIL] hardware catalog gate"
            << std::endl;

        return 1;
    }

    booster_t2::GripperStore store;

    store.update(result);

    const auto snapshot =
        store.snapshot();

    booster_t2::GripperFormatter formatter;

    const auto json =
        formatter.toJson(snapshot);

    if (
        json.find("\"position\":500") ==
        std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout
        << "[PASS] valid scaled parameters"
        << std::endl;

    std::cout
        << "[PASS] position range"
        << std::endl;

    std::cout
        << "[PASS] force range"
        << std::endl;

    std::cout
        << "[PASS] speed range"
        << std::endl;

    std::cout
        << "[PASS] damping blocked"
        << std::endl;

    std::cout
        << "[PASS] hardware catalog gate"
        << std::endl;

    std::cout
        << "[PASS] ControlGripper model"
        << std::endl;

    std::cout
        << "[PASS] gripper store"
        << std::endl;

    std::cout
        << "[PASS] gripper JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 22"
        << std::endl;

    return 0;
}
