#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/arm_state_formatter.hpp"
#include "booster_t2/arm_state_monitor.hpp"
#include "booster_t2/arm_state_service.hpp"
#include "booster_t2/arm_state_store.hpp"
#include "booster_t2/arm_state_validator.hpp"
#include "booster_t2/mock_arm_state_source.hpp"

int main()
{
    booster_t2::MockArmStateSource source;

    booster_t2::ArmStateService service;

    booster_t2::ArmState state;

    if (!service.read(
            source,
            state))
    {
        std::cerr
            << "[FAIL] mock arm state read"
            << std::endl;

        return 1;
    }

    if (
        state.left.size() != 7 ||
        state.right.size() != 7)
    {
        std::cerr
            << "[FAIL] T2 arm joint counts"
            << std::endl;

        return 1;
    }

    if (
        state.left.front().joint_index != 2 ||
        state.left.back().joint_index != 8 ||
        state.right.front().joint_index != 9 ||
        state.right.back().joint_index != 15)
    {
        std::cerr
            << "[FAIL] T2 arm joint mapping"
            << std::endl;

        return 1;
    }

    if (
        state.left[4].name !=
            "LeftWristPitch" ||
        state.left[5].name !=
            "LeftWristYaw" ||
        state.left[6].name !=
            "LeftHandRoll")
    {
        std::cerr
            << "[FAIL] left 7-DOF wrist mapping"
            << std::endl;

        return 1;
    }

    if (
        state.right[4].name !=
            "RightWristPitch" ||
        state.right[5].name !=
            "RightWristYaw" ||
        state.right[6].name !=
            "RightHandRoll")
    {
        std::cerr
            << "[FAIL] right 7-DOF wrist mapping"
            << std::endl;

        return 1;
    }

    booster_t2::ArmStateValidator validator;

    const auto validation =
        validator.validate(state);

    if (!validation.overall_valid)
    {
        std::cerr
            << "[FAIL] arm state validation"
            << std::endl;

        return 1;
    }

    booster_t2::ArmStateStore store;

    store.update(state);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.left.size() != 7 ||
        snapshot.right.size() != 7)
    {
        std::cerr
            << "[FAIL] arm state store"
            << std::endl;

        return 1;
    }

    booster_t2::ArmStateMonitor monitor;

    if (
        monitor.evaluate(
            true,
            true,
            100000000ULL) !=
        booster_t2::ArmStateHealth::OK)
    {
        std::cerr
            << "[FAIL] arm freshness"
            << std::endl;

        return 1;
    }

    if (
        monitor.evaluate(
            true,
            true,
            2000000000ULL) !=
        booster_t2::ArmStateHealth::STALE)
    {
        std::cerr
            << "[FAIL] arm stale detection"
            << std::endl;

        return 1;
    }

    if (
        monitor.evaluate(
            false,
            false,
            0) !=
        booster_t2::ArmStateHealth::DISCONNECTED)
    {
        std::cerr
            << "[FAIL] arm disconnected detection"
            << std::endl;

        return 1;
    }

    auto bad =
        state;

    bad.left[0].dq =
        std::numeric_limits<double>::quiet_NaN();

    if (
        validator.validate(bad).overall_valid)
    {
        std::cerr
            << "[FAIL] non-finite arm rejection"
            << std::endl;

        return 1;
    }

    booster_t2::ArmStateFormatter formatter;

    const auto json =
        formatter.toJson(snapshot);

    std::cout
        << json
        << std::endl;

    if (
        json.find(
            "\"LeftShoulderPitch\"") ==
            std::string::npos ||
        json.find(
            "\"RightHandRoll\"") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] arm JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] mock arm state" << std::endl;
    std::cout << "[PASS] left arm 7 joints" << std::endl;
    std::cout << "[PASS] right arm 7 joints" << std::endl;
    std::cout << "[PASS] T2 arm indices 2-15" << std::endl;
    std::cout << "[PASS] wrist pitch/yaw included" << std::endl;
    std::cout << "[PASS] hand-roll included" << std::endl;
    std::cout << "[PASS] arm state validation" << std::endl;
    std::cout << "[PASS] arm state store" << std::endl;
    std::cout << "[PASS] freshness" << std::endl;
    std::cout << "[PASS] stale detection" << std::endl;
    std::cout << "[PASS] disconnected detection" << std::endl;
    std::cout << "[PASS] non-finite rejection" << std::endl;
    std::cout << "[PASS] arm JSON" << std::endl;
    std::cout << "[PASS] Section 19" << std::endl;

    return 0;
}
