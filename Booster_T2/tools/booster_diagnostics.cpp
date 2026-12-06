#include <iostream>
#include <string>

#include "booster_t2/diagnostics.hpp"
#include "booster_t2/health_monitor.hpp"
#include "booster_t2/mock_state_source.hpp"
#include "booster_t2/state_store.hpp"

int main(int argc, char** argv)
{
    bool json_output = false;

    for (int i = 1; i < argc; ++i)
    {
        if (std::string(argv[i]) == "--json")
        {
            json_output = true;
        }
    }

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

    if (json_output)
    {
        std::cout
            << builder.toJson(snapshot)
            << std::endl;
    }
    else
    {
        std::cout
            << builder.toText(snapshot);
    }

    return 0;
}
