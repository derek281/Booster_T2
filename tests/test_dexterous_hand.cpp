#include <iostream>
#include <string>

#include "booster_t2/dexterous_hand_formatter.hpp"
#include "booster_t2/dexterous_hand_service.hpp"
#include "booster_t2/dexterous_hand_store.hpp"
#include "booster_t2/dexterous_hand_validator.hpp"
#include "booster_t2/mock_dexterous_hand_controller.hpp"

int main()
{
    const auto command =
        booster_t2::
            makeOfficialInspireGraspProfile(
                booster_t2::DexterousSide::RIGHT);

    booster_t2::DexterousHandValidator validator;

    if (
        validator.validate(command) !=
        booster_t2::DexterousStatus::READY)
    {
        std::cerr
            << "[FAIL] official Inspire grasp profile"
            << std::endl;

        return 1;
    }

    if (command.axes.size() != 6)
    {
        std::cerr
            << "[FAIL] six-axis contract"
            << std::endl;

        return 1;
    }

    for (int i = 0; i < 6; ++i)
    {
        if (
            command.axes[i].seq != i ||
            command.axes[i].angle != 350 ||
            command.axes[i].force != 400 ||
            command.axes[i].speed != 800)
        {
            std::cerr
                << "[FAIL] official example values"
                << std::endl;

            return 1;
        }
    }

    auto bad_count = command;

    bad_count.axes.pop_back();

    if (
        validator.validate(bad_count) !=
        booster_t2::DexterousStatus::
            INVALID_AXIS_COUNT)
    {
        std::cerr
            << "[FAIL] axis count validation"
            << std::endl;

        return 1;
    }

    auto bad_seq = command;

    bad_seq.axes[5].seq = 4;

    if (
        validator.validate(bad_seq) !=
        booster_t2::DexterousStatus::
            INVALID_SEQUENCE)
    {
        std::cerr
            << "[FAIL] sequence validation"
            << std::endl;

        return 1;
    }

    auto bad_angle = command;

    bad_angle.axes[0].angle = 1001;

    if (
        validator.validate(bad_angle) !=
        booster_t2::DexterousStatus::
            INVALID_ANGLE)
    {
        std::cerr
            << "[FAIL] angle validation"
            << std::endl;

        return 1;
    }

    auto revo = command;

    revo.hand_type =
        booster_t2::DexterousHandType::REVO;

    if (
        validator.validate(revo) !=
        booster_t2::DexterousStatus::
            HAND_TYPE_UNVERIFIED)
    {
        std::cerr
            << "[FAIL] Revo must remain blocked"
            << std::endl;

        return 1;
    }

    booster_t2::DexterousRequest request;

    request.command = command;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;
    request.service_available = true;
    request.hand_catalog_available = true;
    request.compatible_hand_confirmed = true;
    request.mode_query_valid = true;
    request.damping_mode = false;

    booster_t2::MockDexterousHandController controller;
    booster_t2::DexterousHandService service;

    const auto result =
        service.execute(
            controller,
            request);

    if (
        result.status !=
            booster_t2::DexterousStatus::SUCCESS ||
        !result.sent)
    {
        std::cerr
            << "[FAIL] mock dexterous RPC"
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
        booster_t2::DexterousStatus::
            DAMPING_MODE)
    {
        std::cerr
            << "[FAIL] damping block"
            << std::endl;

        return 1;
    }

    auto missing = request;

    missing.compatible_hand_confirmed = false;

    const auto missing_result =
        service.execute(
            controller,
            missing);

    if (
        missing_result.status !=
        booster_t2::DexterousStatus::
            HARDWARE_UNAVAILABLE)
    {
        std::cerr
            << "[FAIL] hand hardware gate"
            << std::endl;

        return 1;
    }

    booster_t2::DexterousHandStore store;

    store.update(result);

    booster_t2::DexterousHandFormatter formatter;

    const auto json =
        formatter.toJson(
            store.snapshot());

    if (
        json.find("\"seq\":5") ==
            std::string::npos ||
        json.find("\"angle\":350") ==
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
        << "[PASS] six-axis Inspire contract"
        << std::endl;

    std::cout
        << "[PASS] seq 0..5"
        << std::endl;

    std::cout
        << "[PASS] angle 0..1000 validation"
        << std::endl;

    std::cout
        << "[PASS] official grasp values 350/400/800"
        << std::endl;

    std::cout
        << "[PASS] unverified hand types blocked"
        << std::endl;

    std::cout
        << "[PASS] damping blocked"
        << std::endl;

    std::cout
        << "[PASS] GetHands hardware gate"
        << std::endl;

    std::cout
        << "[PASS] dexterous-hand store"
        << std::endl;

    std::cout
        << "[PASS] dexterous-hand JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 23"
        << std::endl;

    return 0;
}
