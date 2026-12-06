#include <iostream>
#include <string>

#include "booster_t2/action_sequence_executor.hpp"
#include "booster_t2/action_sequence_formatter.hpp"
#include "booster_t2/mock_action_sequence_backend.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        if (
            std::string(argv[i]) ==
            "--json")
        {
            json = true;
        }
    }

    auto sequence =
        booster_t2::
            makeDemoActionSequence();

    booster_t2::ActionValidationRequest request;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;

    request.service_available = true;

    request.mode_known = true;
    request.mode_acceptable = true;

    request.artifact_available = true;
    request.trajectory_id_available = true;
    request.configuration_verified = true;

    booster_t2::MockActionSequenceBackend backend;
    booster_t2::ActionSequenceExecutor executor;

    const auto result =
        executor.execute(
            sequence,
            request,
            backend);

    booster_t2::ActionSequenceFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(result)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(result);
    }

    return
        result.status ==
                booster_t2::
                    ActionSequenceStatus::
                        COMPLETED
            ? 0
            : 1;
}
