#include <iostream>
#include <string>

#include "booster_t2/action_sequence_executor.hpp"
#include "booster_t2/action_sequence_formatter.hpp"
#include "booster_t2/action_sequence_store.hpp"
#include "booster_t2/mock_action_sequence_backend.hpp"

int main()
{
    using namespace booster_t2;

    const auto sequence =
        makeDemoActionSequence();

    ActionValidationRequest request;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;

    request.service_available = true;

    request.mode_known = true;
    request.mode_acceptable = true;

    request.artifact_available = true;
    request.trajectory_id_available = true;
    request.configuration_verified = true;

    ActionSequenceExecutor executor;

    /*
     * Successful sequence.
     */
    MockActionSequenceBackend success_backend;

    auto result =
        executor.execute(
            sequence,
            request,
            success_backend);

    if (
        result.status !=
            ActionSequenceStatus::COMPLETED ||
        result.completed_steps !=
            sequence.steps.size())
    {
        std::cerr
            << "[FAIL] successful sequence"
            << std::endl;

        return 1;
    }

    /*
     * Validation failure before execution.
     */
    auto blocked_request =
        request;

    blocked_request.explicit_execute =
        false;

    MockActionSequenceBackend blocked_backend;

    result =
        executor.execute(
            sequence,
            blocked_request,
            blocked_backend);

    if (
        result.status !=
            ActionSequenceStatus::
                BLOCKED_VALIDATION ||
        blocked_backend.callCount() != 0)
    {
        std::cerr
            << "[FAIL] validation block"
            << std::endl;

        return 1;
    }

    /*
     * Execution failure stops later steps.
     */
    MockActionSequenceBackend failure_backend;

    failure_backend.setFailureStep(1);

    result =
        executor.execute(
            sequence,
            request,
            failure_backend);

    if (
        result.status !=
            ActionSequenceStatus::
                FAILED_EXECUTION ||
        result.completed_steps != 1 ||
        failure_backend.callCount() != 2)
    {
        std::cerr
            << "[FAIL] execution failure stop"
            << std::endl;

        return 1;
    }

    /*
     * Timeout stops later steps.
     */
    MockActionSequenceBackend timeout_backend;

    timeout_backend.setTimeoutStep(1);

    result =
        executor.execute(
            sequence,
            request,
            timeout_backend);

    if (
        result.status !=
            ActionSequenceStatus::
                FAILED_TIMEOUT ||
        result.completed_steps != 1 ||
        timeout_backend.callCount() != 2)
    {
        std::cerr
            << "[FAIL] timeout stop"
            << std::endl;

        return 1;
    }

    /*
     * Unsupported action is blocked.
     */
    ActionSequenceDefinition unsupported;

    unsupported.name =
        "unsupported_sequence";

    unsupported.steps.push_back(
        {
            "record",
            ExtendedAction::
                RECORD_TRAJECTORY,
            5000,
            false,
            false,
            false
        });

    MockActionSequenceBackend unsupported_backend;

    result =
        executor.execute(
            unsupported,
            request,
            unsupported_backend);

    if (
        result.status !=
            ActionSequenceStatus::
                BLOCKED_VALIDATION ||
        unsupported_backend.callCount() != 0)
    {
        std::cerr
            << "[FAIL] unsupported action block"
            << std::endl;

        return 1;
    }

    /*
     * Store and JSON.
     */
    MockActionSequenceBackend final_backend;

    result =
        executor.execute(
            sequence,
            request,
            final_backend);

    ActionSequenceStore store;

    store.update(result);

    ActionSequenceFormatter formatter;

    const auto json =
        formatter.toJson(
            store.snapshot());

    if (
        json.find("\"COMPLETED\"") ==
            std::string::npos ||
        json.find("\"completed_steps\":3") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] sequence JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout
        << "[PASS] sequential validation"
        << std::endl;

    std::cout
        << "[PASS] successful 3-step sequence"
        << std::endl;

    std::cout
        << "[PASS] validation failure prevents execution"
        << std::endl;

    std::cout
        << "[PASS] execution failure stops sequence"
        << std::endl;

    std::cout
        << "[PASS] timeout stops sequence"
        << std::endl;

    std::cout
        << "[PASS] unsupported action blocked"
        << std::endl;

    std::cout
        << "[PASS] sequence store"
        << std::endl;

    std::cout
        << "[PASS] sequence JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 26"
        << std::endl;

    return 0;
}
