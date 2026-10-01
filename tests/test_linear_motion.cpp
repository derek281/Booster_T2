#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/linear_motion_formatter.hpp"
#include "booster_t2/linear_motion_service.hpp"
#include "booster_t2/linear_motion_store.hpp"
#include "booster_t2/linear_motion_validator.hpp"

int main()
{
    booster_t2::LinearMotionService service;

    /*
     * Command gate test.
     */
    booster_t2::LinearMotionRequest blocked;

    blocked.direction =
        booster_t2::LinearMotionDirection::FORWARD;

    blocked.speed_mps = 0.10F;
    blocked.duration_ms = 1000;

    blocked.enable_hardware = false;
    blocked.enable_commands = false;
    blocked.explicit_execute = false;

    auto blocked_result =
        service.executeMock(blocked);

    if (
        blocked_result.status !=
            booster_t2::LinearMotionStatus::BLOCKED ||
        blocked_result.command_sent)
    {
        std::cerr
            << "[FAIL] motion command gate"
            << std::endl;

        return 1;
    }

    /*
     * Forward.
     */
    booster_t2::LinearMotionRequest forward;

    forward.direction =
        booster_t2::LinearMotionDirection::FORWARD;

    forward.speed_mps = 0.10F;
    forward.duration_ms = 1000;

    forward.enable_hardware = true;
    forward.enable_commands = true;
    forward.explicit_execute = true;

    auto forward_result =
        service.executeMock(forward);

    if (
        forward_result.status !=
            booster_t2::LinearMotionStatus::SUCCESS ||
        forward_result.commanded_vx_mps <= 0.0F ||
        !forward_result.stop_sent)
    {
        std::cerr
            << "[FAIL] forward command"
            << std::endl;

        return 1;
    }

    /*
     * Backward.
     */
    booster_t2::LinearMotionRequest backward =
        forward;

    backward.direction =
        booster_t2::LinearMotionDirection::BACKWARD;

    auto backward_result =
        service.executeMock(backward);

    if (
        backward_result.status !=
            booster_t2::LinearMotionStatus::SUCCESS ||
        backward_result.commanded_vx_mps >= 0.0F ||
        !backward_result.stop_sent)
    {
        std::cerr
            << "[FAIL] backward command"
            << std::endl;

        return 1;
    }

    /*
     * Excessive development test speed.
     */
    auto excessive =
        forward;

    excessive.speed_mps = 9.0F;

    auto excessive_result =
        service.executeMock(excessive);

    if (
        excessive_result.status !=
        booster_t2::LinearMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] excessive speed rejection"
            << std::endl;

        return 1;
    }

    /*
     * Zero duration must reject.
     */
    auto zero_duration =
        forward;

    zero_duration.duration_ms = 0;

    if (
        service.executeMock(zero_duration).status !=
        booster_t2::LinearMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] duration validation"
            << std::endl;

        return 1;
    }

    booster_t2::LinearMotionStore store;

    store.update(backward_result);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.direction !=
        booster_t2::LinearMotionDirection::BACKWARD)
    {
        std::cerr
            << "[FAIL] linear motion store"
            << std::endl;

        return 1;
    }

    booster_t2::LinearMotionFormatter formatter;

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
            << "[FAIL] locomotion JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] command gate" << std::endl;
    std::cout << "[PASS] forward command" << std::endl;
    std::cout << "[PASS] backward command" << std::endl;
    std::cout << "[PASS] stop-after-motion" << std::endl;
    std::cout << "[PASS] speed validation" << std::endl;
    std::cout << "[PASS] duration validation" << std::endl;
    std::cout << "[PASS] motion store" << std::endl;
    std::cout << "[PASS] locomotion JSON" << std::endl;
    std::cout << "[PASS] Section 13" << std::endl;

    return 0;
}
