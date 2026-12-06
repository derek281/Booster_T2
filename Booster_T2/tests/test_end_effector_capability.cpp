#include <iostream>
#include <string>

#include "booster_t2/end_effector_formatter.hpp"
#include "booster_t2/end_effector_guard.hpp"
#include "booster_t2/end_effector_service.hpp"

int main()
{
    booster_t2::EndEffectorService service;
    booster_t2::EndEffectorGuard guard;
    booster_t2::EndEffectorFormatter formatter;

    const auto single =
        service.queryT2(
            booster_t2::EndEffectorOperation::
                SINGLE_HAND_CARTESIAN_MOVE);

    if (
        single.support !=
            booster_t2::EndEffectorSupport::
                UNSUPPORTED_T2 ||
        single.command_allowed)
    {
        std::cerr
            << "[FAIL] single-hand Cartesian guard"
            << std::endl;

        return 1;
    }

    const auto dual =
        service.queryT2(
            booster_t2::EndEffectorOperation::
                DUAL_HAND_CARTESIAN_MOVE);

    if (
        dual.support !=
            booster_t2::EndEffectorSupport::
                UNSUPPORTED_T2 ||
        dual.command_allowed)
    {
        std::cerr
            << "[FAIL] dual-hand Cartesian guard"
            << std::endl;

        return 1;
    }

    const auto stop =
        service.queryT2(
            booster_t2::EndEffectorOperation::
                STOP_CARTESIAN_MOVE);

    if (
        stop.support !=
            booster_t2::EndEffectorSupport::
                UNSUPPORTED_T2 ||
        stop.command_allowed)
    {
        std::cerr
            << "[FAIL] stop Cartesian guard"
            << std::endl;

        return 1;
    }

    const auto gripper =
        service.queryT2(
            booster_t2::EndEffectorOperation::
                GRIPPER_CONTROL);

    if (
        gripper.support !=
        booster_t2::EndEffectorSupport::
            DEFERRED_TO_SECTION_22)
    {
        std::cerr
            << "[FAIL] gripper separation"
            << std::endl;

        return 1;
    }

    const auto dexterous =
        service.queryT2(
            booster_t2::EndEffectorOperation::
                DEXTEROUS_HAND_CONTROL);

    if (
        dexterous.support !=
        booster_t2::EndEffectorSupport::
            DEFERRED_TO_SECTION_23)
    {
        std::cerr
            << "[FAIL] dexterous-hand separation"
            << std::endl;

        return 1;
    }

    if (
        guard.allowForT2(
            booster_t2::EndEffectorOperation::
                SINGLE_HAND_CARTESIAN_MOVE))
    {
        std::cerr
            << "[FAIL] unsupported command allowed"
            << std::endl;

        return 1;
    }

    const auto json =
        formatter.toJson(single);

    if (
        json.find("UNSUPPORTED_T2") ==
        std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON output"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout
        << "[PASS] single-hand Cartesian blocked on T2"
        << std::endl;

    std::cout
        << "[PASS] dual-hand Cartesian blocked on T2"
        << std::endl;

    std::cout
        << "[PASS] Cartesian stop blocked on T2"
        << std::endl;

    std::cout
        << "[PASS] gripper deferred to Section 22"
        << std::endl;

    std::cout
        << "[PASS] dexterous hand deferred to Section 23"
        << std::endl;

    std::cout
        << "[PASS] no low-level fallback"
        << std::endl;

    std::cout
        << "[PASS] Section 21"
        << std::endl;

    return 0;
}
