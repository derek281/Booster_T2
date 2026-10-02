#include <cmath>
#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/omni_motion_formatter.hpp"
#include "booster_t2/omni_motion_service.hpp"
#include "booster_t2/omni_motion_store.hpp"

namespace {

bool Near(
    float a,
    float b,
    float epsilon = 1e-5F)
{
    return std::fabs(a - b) <= epsilon;
}

}  // namespace

int main()
{
    booster_t2::OmniMotionService service;

    /*
     * Gate block.
     */
    booster_t2::OmniMotionRequest blocked;

    blocked.vx_mps = 0.08F;
    blocked.vy_mps = 0.06F;
    blocked.vyaw_rad_s = 0.15F;
    blocked.duration_ms = 1000;

    const auto blocked_result =
        service.executeMock(blocked);

    if (
        blocked_result.status !=
            booster_t2::OmniMotionStatus::BLOCKED ||
        blocked_result.command_sent)
    {
        std::cerr
            << "[FAIL] command gate"
            << std::endl;

        return 1;
    }

    /*
     * Combined positive command.
     */
    booster_t2::OmniMotionRequest positive;

    positive.vx_mps = 0.08F;
    positive.vy_mps = 0.06F;
    positive.vyaw_rad_s = 0.15F;
    positive.duration_ms = 1000;

    positive.enable_hardware = true;
    positive.enable_commands = true;
    positive.explicit_execute = true;

    const auto positive_result =
        service.executeMock(positive);

    if (
        positive_result.status !=
            booster_t2::OmniMotionStatus::SUCCESS ||
        !Near(
            positive_result.commanded_vx_mps,
            0.08F) ||
        !Near(
            positive_result.commanded_vy_mps,
            0.06F) ||
        !Near(
            positive_result.commanded_vyaw_rad_s,
            0.15F) ||
        !positive_result.stop_sent)
    {
        std::cerr
            << "[FAIL] combined positive command"
            << std::endl;

        return 1;
    }

    /*
     * Combined negative command.
     */
    auto negative =
        positive;

    negative.vx_mps = -0.08F;
    negative.vy_mps = -0.06F;
    negative.vyaw_rad_s = -0.15F;

    const auto negative_result =
        service.executeMock(negative);

    if (
        negative_result.status !=
            booster_t2::OmniMotionStatus::SUCCESS ||
        !Near(
            negative_result.commanded_vx_mps,
            -0.08F) ||
        !Near(
            negative_result.commanded_vy_mps,
            -0.06F) ||
        !Near(
            negative_result.commanded_vyaw_rad_s,
            -0.15F) ||
        !negative_result.stop_sent)
    {
        std::cerr
            << "[FAIL] combined negative command"
            << std::endl;

        return 1;
    }

    /*
     * Single-axis requests must also remain valid.
     */
    auto vx_only =
        positive;

    vx_only.vy_mps = 0.0F;
    vx_only.vyaw_rad_s = 0.0F;

    if (
        service.executeMock(vx_only).status !=
        booster_t2::OmniMotionStatus::SUCCESS)
    {
        std::cerr
            << "[FAIL] vx-only compatibility"
            << std::endl;

        return 1;
    }

    auto vy_only =
        positive;

    vy_only.vx_mps = 0.0F;
    vy_only.vyaw_rad_s = 0.0F;

    if (
        service.executeMock(vy_only).status !=
        booster_t2::OmniMotionStatus::SUCCESS)
    {
        std::cerr
            << "[FAIL] vy-only compatibility"
            << std::endl;

        return 1;
    }

    auto yaw_only =
        positive;

    yaw_only.vx_mps = 0.0F;
    yaw_only.vy_mps = 0.0F;

    if (
        service.executeMock(yaw_only).status !=
        booster_t2::OmniMotionStatus::SUCCESS)
    {
        std::cerr
            << "[FAIL] yaw-only compatibility"
            << std::endl;

        return 1;
    }

    /*
     * Zero vector should not be treated as a motion request.
     */
    auto zero =
        positive;

    zero.vx_mps = 0.0F;
    zero.vy_mps = 0.0F;
    zero.vyaw_rad_s = 0.0F;

    if (
        service.executeMock(zero).status !=
        booster_t2::OmniMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] zero-vector rejection"
            << std::endl;

        return 1;
    }

    /*
     * Development limit tests.
     */
    auto bad_vx =
        positive;

    bad_vx.vx_mps = 9.0F;

    if (
        service.executeMock(bad_vx).status !=
        booster_t2::OmniMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] vx limit"
            << std::endl;

        return 1;
    }

    auto bad_vy =
        positive;

    bad_vy.vy_mps = 9.0F;

    if (
        service.executeMock(bad_vy).status !=
        booster_t2::OmniMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] vy limit"
            << std::endl;

        return 1;
    }

    auto bad_yaw =
        positive;

    bad_yaw.vyaw_rad_s = 9.0F;

    if (
        service.executeMock(bad_yaw).status !=
        booster_t2::OmniMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] vyaw limit"
            << std::endl;

        return 1;
    }

    auto zero_duration =
        positive;

    zero_duration.duration_ms = 0;

    if (
        service.executeMock(zero_duration).status !=
        booster_t2::OmniMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] duration validation"
            << std::endl;

        return 1;
    }

    auto nonfinite =
        positive;

    nonfinite.vx_mps =
        std::numeric_limits<float>::quiet_NaN();

    if (
        service.executeMock(nonfinite).status !=
        booster_t2::OmniMotionStatus::INVALID_REQUEST)
    {
        std::cerr
            << "[FAIL] non-finite rejection"
            << std::endl;

        return 1;
    }

    booster_t2::OmniMotionStore store;

    store.update(negative_result);

    const auto snapshot =
        store.snapshot();

    if (
        !Near(
            snapshot.commanded_vx_mps,
            -0.08F))
    {
        std::cerr
            << "[FAIL] omni store"
            << std::endl;

        return 1;
    }

    booster_t2::OmniMotionFormatter formatter;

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
            << "[FAIL] omni JSON"
            << std::endl;

        return 1;
    }

    std::cout << "[PASS] command gate" << std::endl;
    std::cout << "[PASS] combined positive command" << std::endl;
    std::cout << "[PASS] combined negative command" << std::endl;
    std::cout << "[PASS] vx-only compatibility" << std::endl;
    std::cout << "[PASS] vy-only compatibility" << std::endl;
    std::cout << "[PASS] yaw-only compatibility" << std::endl;
    std::cout << "[PASS] stop-after-motion" << std::endl;
    std::cout << "[PASS] zero-vector rejection" << std::endl;
    std::cout << "[PASS] component limits" << std::endl;
    std::cout << "[PASS] duration validation" << std::endl;
    std::cout << "[PASS] non-finite rejection" << std::endl;
    std::cout << "[PASS] omni store" << std::endl;
    std::cout << "[PASS] omni JSON" << std::endl;
    std::cout << "[PASS] Section 16" << std::endl;

    return 0;
}
