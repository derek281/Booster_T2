#include <iostream>
#include <string>

#include "booster_t2/mode_status_formatter.hpp"
#include "booster_t2/mode_status_service.hpp"
#include "booster_t2/mode_status_store.hpp"

int main()
{
    booster_t2::ModeStatusService service;

    auto result =
        service.query(
            booster_t2::StartupProfile::MOCK);

    std::cout
        << "query_state="
        << booster_t2::modeStatusQueryStateToString(
            result.query_state)
        << std::endl;

    std::cout
        << "mode="
        << result.current_mode
        << std::endl;

    std::cout
        << "body_control="
        << result.current_body_control
        << std::endl;

    std::cout
        << "action_count="
        << result.current_actions.size()
        << std::endl;

    if (
        result.query_state !=
        booster_t2::ModeStatusQueryState::OK)
    {
        std::cerr
            << "[FAIL] mock mode/status query"
            << std::endl;

        return 1;
    }

    if (
        !result.mode_valid ||
        !result.status_valid)
    {
        std::cerr
            << "[FAIL] mock validity"
            << std::endl;

        return 1;
    }

    booster_t2::ModeStatusStore store;

    store.update(result);

    auto snapshot =
        store.snapshot();

    if (!snapshot.connected)
    {
        std::cerr
            << "[FAIL] mode/status store"
            << std::endl;

        return 1;
    }

    booster_t2::ModeStatusFormatter formatter;

    auto json =
        formatter.toJson(snapshot);

    std::cout
        << json
        << std::endl;

    if (
        json.find("\"current_mode\":2")
        == std::string::npos)
    {
        std::cerr
            << "[FAIL] mode/status JSON"
            << std::endl;

        return 1;
    }

    auto real =
        service.query(
            booster_t2::StartupProfile::REAL_READONLY);

    if (
        real.query_state !=
        booster_t2::ModeStatusQueryState::SERVICE_UNAVAILABLE)
    {
        std::cerr
            << "[FAIL] real-readonly gate"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] mock mode/status"
        << std::endl;

    std::cout
        << "[PASS] mode/status store"
        << std::endl;

    std::cout
        << "[PASS] mode/status JSON"
        << std::endl;

    std::cout
        << "[PASS] real-readonly hardware gate"
        << std::endl;

    std::cout
        << "[PASS] Section 07"
        << std::endl;

    return 0;
}
