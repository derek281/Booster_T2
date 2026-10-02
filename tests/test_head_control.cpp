#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/head_control_formatter.hpp"
#include "booster_t2/head_control_service.hpp"
#include "booster_t2/head_control_store.hpp"

namespace {

booster_t2::HeadCommandRequest
BaseRequest()
{
    booster_t2::HeadCommandRequest r;

    r.enable_hardware = true;
    r.enable_commands = true;
    r.explicit_execute = true;

    return r;
}

}  // namespace

int main()
{
    booster_t2::HeadControlService service;

    /*
     * Gate test.
     */
    auto blocked =
        BaseRequest();

    blocked.type =
        booster_t2::HeadCommandType::
            POSITION_WITH_TIME;

    blocked.pitch_rad = 0.10F;
    blocked.yaw_rad = 0.15F;
    blocked.time_millis = 1000;

    blocked.explicit_execute = false;

    const auto blocked_result =
        service.executeMock(blocked);

    if (
        blocked_result.status !=
            booster_t2::HeadCommandStatus::BLOCKED ||
        blocked_result.command_sent)
    {
        std::cerr
            << "[FAIL] head command gate"
            << std::endl;

        return 1;
    }

    /*
     * RotateHead.
     */
    auto position =
        BaseRequest();

    position.type =
        booster_t2::HeadCommandType::POSITION;

    position.pitch_rad = 0.10F;
    position.yaw_rad = -0.10F;

    const auto position_result =
        service.executeMock(position);

    if (
        position_result.status !=
            booster_t2::HeadCommandStatus::SUCCESS)
    {
        std::cerr
            << "[FAIL] RotateHead mock"
            << std::endl;

        return 1;
    }

    /*
     * RotateHeadWithTime.
     */
    auto timed =
        BaseRequest();

    timed.type =
        booster_t2::HeadCommandType::
            POSITION_WITH_TIME;

    timed.pitch_rad = 0.10F;
    timed.yaw_rad = 0.15F;
    timed.time_millis = 1000;

    const auto timed_result =
        service.executeMock(timed);

    if (
        timed_result.status !=
            booster_t2::HeadCommandStatus::SUCCESS)
    {
        std::cerr
            << "[FAIL] RotateHeadWithTime mock"
            << std::endl;

        return 1;
    }

    /*
     * RotateHeadWithDirection.
     */
    auto direction =
        BaseRequest();

    direction.type =
        booster_t2::HeadCommandType::DIRECTION;

    direction.pitch_direction = 1;
    direction.yaw_direction = -1;

    const auto direction_result =
        service.executeMock(direction);

    if (
        direction_result.status !=
            booster_t2::HeadCommandStatus::SUCCESS)
    {
        std::cerr
            << "[FAIL] RotateHeadWithDirection mock"
            << std::endl;

        return 1;
    }

    /*
     * Invalid direction.
     */
    auto bad_direction =
        direction;

    bad_direction.pitch_direction = 2;

    if (
        service.executeMock(bad_direction).status !=
        booster_t2::HeadCommandStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] head direction validation"
            << std::endl;

        return 1;
    }

    /*
     * Application test angle limit.
     */
    auto bad_angle =
        timed;

    bad_angle.pitch_rad = 9.0F;

    if (
        service.executeMock(bad_angle).status !=
        booster_t2::HeadCommandStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] head angle validation"
            << std::endl;

        return 1;
    }

    /*
     * Non-finite rejection.
     */
    auto nonfinite =
        timed;

    nonfinite.yaw_rad =
        std::numeric_limits<float>::quiet_NaN();

    if (
        service.executeMock(nonfinite).status !=
        booster_t2::HeadCommandStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] non-finite rejection"
            << std::endl;

        return 1;
    }

    /*
     * Invalid timing.
     */
    auto bad_time =
        timed;

    bad_time.time_millis = 0;

    if (
        service.executeMock(bad_time).status !=
        booster_t2::HeadCommandStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] head timing validation"
            << std::endl;

        return 1;
    }

    booster_t2::HeadControlStore store;

    store.update(timed_result);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.type !=
        booster_t2::HeadCommandType::
            POSITION_WITH_TIME)
    {
        std::cerr
            << "[FAIL] head store"
            << std::endl;

        return 1;
    }

    booster_t2::HeadControlFormatter formatter;

    const auto json =
        formatter.toJson(snapshot);

    std::cout
        << json
        << std::endl;

    if (
        json.find(
            "\"status\":\"SUCCESS\"") ==
        std::string::npos)
    {
        std::cerr
            << "[FAIL] head JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] command gate" << std::endl;
    std::cout << "[PASS] RotateHead model" << std::endl;
    std::cout << "[PASS] RotateHeadWithTime model" << std::endl;
    std::cout << "[PASS] RotateHeadWithDirection model" << std::endl;
    std::cout << "[PASS] direction validation" << std::endl;
    std::cout << "[PASS] application angle validation" << std::endl;
    std::cout << "[PASS] non-finite rejection" << std::endl;
    std::cout << "[PASS] time validation" << std::endl;
    std::cout << "[PASS] head store" << std::endl;
    std::cout << "[PASS] head JSON" << std::endl;
    std::cout << "[PASS] Section 18" << std::endl;

    return 0;
}
