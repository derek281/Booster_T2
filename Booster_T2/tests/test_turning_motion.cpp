#include <iostream>
#include <string>

#include "booster_t2/turning_motion_formatter.hpp"
#include "booster_t2/turning_motion_service.hpp"
#include "booster_t2/turning_motion_store.hpp"

int main()
{
    booster_t2::TurningMotionService service;

    /*
     * Gate must block command when authorization
     * is not explicitly enabled.
     */
    booster_t2::TurningMotionRequest blocked;

    blocked.direction =
        booster_t2::TurningDirection::LEFT;

    blocked.yaw_rate_rad_s = 0.20F;
    blocked.duration_ms = 1000;

    blocked.enable_hardware = false;
    blocked.enable_commands = false;
    blocked.explicit_execute = false;

    const auto blocked_result =
        service.executeMock(blocked);

    if (
        blocked_result.status !=
            booster_t2::TurningMotionStatus::BLOCKED ||
        blocked_result.command_sent)
    {
        std::cerr
            << "[FAIL] command gate"
            << std::endl;

        return 1;
    }

    /*
     * Intended left / CCW.
     */
    booster_t2::TurningMotionRequest left;

    left.direction =
        booster_t2::TurningDirection::LEFT;

    left.yaw_rate_rad_s = 0.20F;
    left.duration_ms = 1000;

    left.enable_hardware = true;
    left.enable_commands = true;
    left.explicit_execute = true;

    const auto left_result =
        service.executeMock(left);

    if (
        left_result.status !=
            booster_t2::TurningMotionStatus::SUCCESS ||
        left_result.commanded_vyaw_rad_s <= 0.0F ||
        !left_result.stop_sent)
    {
        std::cerr
            << "[FAIL] left turning command"
            << std::endl;

        return 1;
    }

    /*
     * Intended right / CW.
     */
    auto right = left;

    right.direction =
        booster_t2::TurningDirection::RIGHT;

    const auto right_result =
        service.executeMock(right);

    if (
        right_result.status !=
            booster_t2::TurningMotionStatus::SUCCESS ||
        right_result.commanded_vyaw_rad_s >= 0.0F ||
        !right_result.stop_sent)
    {
        std::cerr
            << "[FAIL] right turning command"
            << std::endl;

        return 1;
    }

    /*
     * Reject excessive application-test yaw rate.
     */
    auto excessive =
        left;

    excessive.yaw_rate_rad_s = 9.0F;

    if (
        service.executeMock(excessive).status !=
        booster_t2::TurningMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] excessive yaw rejection"
            << std::endl;

        return 1;
    }

    /*
     * Reject zero duration.
     */
    auto zero_duration =
        left;

    zero_duration.duration_ms = 0;

    if (
        service.executeMock(zero_duration).status !=
        booster_t2::TurningMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] duration validation"
            << std::endl;

        return 1;
    }

    booster_t2::TurningMotionStore store;

    store.update(right_result);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.direction !=
        booster_t2::TurningDirection::RIGHT)
    {
        std::cerr
            << "[FAIL] turning store"
            << std::endl;

        return 1;
    }

    booster_t2::TurningMotionFormatter formatter;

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
            << "[FAIL] turning JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] command gate" << std::endl;
    std::cout << "[PASS] mock intended-left turn" << std::endl;
    std::cout << "[PASS] mock intended-right turn" << std::endl;
    std::cout << "[PASS] stop-after-turn" << std::endl;
    std::cout << "[PASS] yaw-rate validation" << std::endl;
    std::cout << "[PASS] duration validation" << std::endl;
    std::cout << "[PASS] turning store" << std::endl;
    std::cout << "[PASS] turning JSON" << std::endl;
    std::cout << "[PASS] Section 15" << std::endl;

    return 0;
}
