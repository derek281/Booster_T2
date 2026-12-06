#include <iostream>
#include <string>

#include "booster_t2/lateral_motion_formatter.hpp"
#include "booster_t2/lateral_motion_service.hpp"
#include "booster_t2/lateral_motion_store.hpp"

int main()
{
    booster_t2::LateralMotionService service;

    booster_t2::LateralMotionRequest blocked;

    blocked.direction =
        booster_t2::LateralDirection::LEFT;

    blocked.speed_mps = 0.10F;
    blocked.duration_ms = 1000;

    blocked.enable_hardware = false;
    blocked.enable_commands = false;
    blocked.explicit_execute = false;

    auto blocked_result =
        service.executeMock(blocked);

    if (
        blocked_result.status !=
            booster_t2::LateralMotionStatus::BLOCKED ||
        blocked_result.command_sent)
    {
        std::cerr
            << "[FAIL] command gate"
            << std::endl;

        return 1;
    }

    booster_t2::LateralMotionRequest left;

    left.direction =
        booster_t2::LateralDirection::LEFT;

    left.speed_mps = 0.10F;
    left.duration_ms = 1000;

    left.enable_hardware = true;
    left.enable_commands = true;
    left.explicit_execute = true;

    auto left_result =
        service.executeMock(left);

    if (
        left_result.status !=
            booster_t2::LateralMotionStatus::SUCCESS ||
        left_result.commanded_vy_mps <= 0.0F ||
        !left_result.stop_sent)
    {
        std::cerr
            << "[FAIL] left command"
            << std::endl;

        return 1;
    }

    auto right = left;

    right.direction =
        booster_t2::LateralDirection::RIGHT;

    auto right_result =
        service.executeMock(right);

    if (
        right_result.status !=
            booster_t2::LateralMotionStatus::SUCCESS ||
        right_result.commanded_vy_mps >= 0.0F ||
        !right_result.stop_sent)
    {
        std::cerr
            << "[FAIL] right command"
            << std::endl;

        return 1;
    }

    auto excessive =
        left;

    excessive.speed_mps = 9.0F;

    if (
        service.executeMock(excessive).status !=
        booster_t2::LateralMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] excessive speed rejection"
            << std::endl;

        return 1;
    }

    auto zero_duration =
        left;

    zero_duration.duration_ms = 0;

    if (
        service.executeMock(zero_duration).status !=
        booster_t2::LateralMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] zero duration rejection"
            << std::endl;

        return 1;
    }

    booster_t2::LateralMotionStore store;

    store.update(right_result);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.direction !=
        booster_t2::LateralDirection::RIGHT)
    {
        std::cerr
            << "[FAIL] lateral store"
            << std::endl;

        return 1;
    }

    booster_t2::LateralMotionFormatter formatter;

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
            << "[FAIL] lateral JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] command gate" << std::endl;
    std::cout << "[PASS] mock left" << std::endl;
    std::cout << "[PASS] mock right" << std::endl;
    std::cout << "[PASS] stop-after-motion" << std::endl;
    std::cout << "[PASS] speed validation" << std::endl;
    std::cout << "[PASS] duration validation" << std::endl;
    std::cout << "[PASS] lateral store" << std::endl;
    std::cout << "[PASS] lateral JSON" << std::endl;
    std::cout << "[PASS] Section 14" << std::endl;

    return 0;
}
