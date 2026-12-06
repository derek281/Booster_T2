#include <iostream>
#include <string>

#include "booster_t2/booster_t2_wrapper.hpp"
#include "booster_t2/booster_t2_wrapper_formatter.hpp"


using namespace booster_t2;


int main()
{
    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REUSABLE WRAPPER\n"
        << " STATUS / DRY-RUN DEMONSTRATION\n"
        << "============================================================\n";


    BoosterT2Wrapper wrapper;


    if(
        !wrapper.Initialize(
            "unbound-official-backend"))
    {
        std::cout
            << "[FAIL] initialization"
            << std::endl;

        return 1;
    }


    WrapperCapabilities capabilities;

    capabilities.read_only_state = true;

    capabilities.posture = true;

    capabilities.locomotion = true;

    capabilities.builtin_action = true;

    capabilities.head = true;


    wrapper.SetCapabilities(
        capabilities);


    if(
        !wrapper.SetApplicationState(
            ApplicationState::READY,
            "CLI ready"))
    {
        std::cout
            << "[FAIL] READY transition"
            << std::endl;

        return 1;
    }


    if(
        !wrapper.SetApplicationState(
            ApplicationState::ACTIVE,
            "CLI active"))
    {
        std::cout
            << "[FAIL] ACTIVE transition"
            << std::endl;

        return 1;
    }


    WrapperOperationRequest request;

    request.operation =
        WrapperOperation::LOCOMOTION;

    request.value_a =
        0.08;

    request.duration_ms =
        1000;

    request.execute =
        false;


    const auto result =
        wrapper.Request(
            request);


    std::cout
        << BoosterT2WrapperFormatter::
               FormatStatus(
                   wrapper.Status())
        << std::endl;


    std::cout
        << BoosterT2WrapperFormatter::
               FormatCapabilities(
                   wrapper.Capabilities())
        << std::endl;


    std::cout
        << BoosterT2WrapperFormatter::
               FormatResult(
                   result)
        << std::endl;


    if(
        !result.accepted ||
        result.executed)
    {
        std::cout
            << "[FAIL] dry-run wrapper behavior"
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] wrapper CLI"
        << std::endl;


    return 0;
}
