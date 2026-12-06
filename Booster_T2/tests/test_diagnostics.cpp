#include <iostream>
#include <string>

#include "booster_t2/diagnostics.hpp"
#include "booster_t2/health_monitor.hpp"
#include "booster_t2/mock_state_source.hpp"
#include "booster_t2/state_store.hpp"

int main()
{
    booster_t2::StateStore store;

    booster_t2::MockStateSource source(store);

    source.publishTestState();

    const auto state =
        store.snapshot();

    booster_t2::HealthMonitor monitor;

    const uint64_t now_ns =
        1200000000ULL;

    const auto health =
        monitor.evaluate(
            state,
            now_ns);

    booster_t2::DiagnosticsBuilder builder;

    const auto snapshot =
        builder.build(
            state,
            health,
            now_ns);

    const auto text =
        builder.toText(snapshot);

    const auto json =
        builder.toJson(snapshot);

    std::cout
        << "---------------- TEXT ----------------"
        << std::endl;

    std::cout
        << text
        << std::endl;

    std::cout
        << "---------------- JSON ----------------"
        << std::endl;

    std::cout
        << json
        << std::endl;

    if (snapshot.overall_health != "OK")
    {
        std::cerr
            << "[FAIL] overall health"
            << std::endl;

        return 1;
    }

    if (!snapshot.connected)
    {
        std::cerr
            << "[FAIL] connected flag"
            << std::endl;

        return 1;
    }

    if (snapshot.joint_count != 31)
    {
        std::cerr
            << "[FAIL] joint count"
            << std::endl;

        return 1;
    }

    if (
        json.find("\"overall_health\":\"OK\"")
        == std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON health field"
            << std::endl;

        return 1;
    }

    if (
        json.find("\"joint_count\":31")
        == std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON joint count"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] Section 05-06 diagnostics"
        << std::endl;

    return 0;
}
