#include <iostream>
#include <limits>
#include <string>

#include "booster_t2/booster_t2_wrapper.hpp"
#include "booster_t2/booster_t2_wrapper_formatter.hpp"


using namespace booster_t2;


namespace
{


bool Expect(
    bool condition,
    const std::string& name
)
{
    if(condition)
    {
        std::cout
            << "[PASS] "
            << name
            << std::endl;

        return true;
    }


    std::cout
        << "[FAIL] "
        << name
        << std::endl;


    return false;
}


}


int main()
{
    int failures = 0;


    BoosterT2Wrapper wrapper;


    WrapperOperationRequest request;

    request.operation =
        WrapperOperation::LOCOMOTION;


    auto result =
        wrapper.Request(request);


    if(
        !Expect(
            result.code ==
                WrapperResultCode::NOT_INITIALIZED,
            "request rejected before initialization"))
    {
        ++failures;
    }


    if(
        !Expect(
            wrapper.Initialize(
                "mock-official-backend"),
            "wrapper initialization"))
    {
        ++failures;
    }


    if(
        !Expect(
            wrapper.ApplicationStateValue() ==
                ApplicationState::IDLE,
            "initialization -> IDLE"))
    {
        ++failures;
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
        !Expect(
            wrapper.Capabilities().locomotion,
            "locomotion capability"))
    {
        ++failures;
    }


    request.execute = false;


    result =
        wrapper.Request(request);


    if(
        !Expect(
            result.code ==
                WrapperResultCode::
                    APPLICATION_STATE_REJECTED,
            "non-ACTIVE operation rejection"))
    {
        ++failures;
    }


    if(
        !Expect(
            wrapper.SetApplicationState(
                ApplicationState::READY,
                "wrapper ready"),
            "IDLE -> READY"))
    {
        ++failures;
    }


    if(
        !Expect(
            wrapper.SetApplicationState(
                ApplicationState::ACTIVE,
                "wrapper active"),
            "READY -> ACTIVE"))
    {
        ++failures;
    }


    result =
        wrapper.Request(request);


    if(
        !Expect(
            result.accepted &&
            !result.executed &&
            result.code ==
                WrapperResultCode::SUCCESS,
            "dry-run high-level request"))
    {
        ++failures;
    }


    bool backend_called = false;


    wrapper.SetBackend(
        WrapperOperation::LOCOMOTION,
        [&backend_called](
            const WrapperOperationRequest& backend_request,
            std::string& reason)
        {
            backend_called = true;

            if(
                backend_request.duration_ms >
                3000)
            {
                reason =
                    "backend duration rejection";

                return false;
            }

            reason =
                "mock official backend accepted";

            return true;
        });


    request.execute = true;
    request.duration_ms = 1000;


    result =
        wrapper.Request(request);


    if(
        !Expect(
            result.code ==
                WrapperResultCode::
                    EXECUTION_DISABLED &&
            !backend_called,
            "execution-disabled gate"))
    {
        ++failures;
    }


    if(
        !Expect(
            wrapper.SetExecutionEnabled(true),
            "execution enable"))
    {
        ++failures;
    }


    result =
        wrapper.Request(request);


    if(
        !Expect(
            result.accepted &&
            result.executed &&
            backend_called &&
            result.code ==
                WrapperResultCode::SUCCESS,
            "injected backend execution"))
    {
        ++failures;
    }


    request.duration_ms = 5000;


    result =
        wrapper.Request(request);


    if(
        !Expect(
            result.code ==
                WrapperResultCode::
                    BACKEND_REJECTED &&
            !result.executed,
            "backend rejection propagation"))
    {
        ++failures;
    }


    WrapperOperationRequest unavailable;

    unavailable.operation =
        WrapperOperation::GRIPPER;

    unavailable.execute = false;


    result =
        wrapper.Request(unavailable);


    if(
        !Expect(
            result.code ==
                WrapperResultCode::
                    BACKEND_UNAVAILABLE,
            "capability unavailable rejection"))
    {
        ++failures;
    }


    WrapperOperationRequest invalid;

    invalid.operation =
        WrapperOperation::LOCOMOTION;

    invalid.value_a =
        std::numeric_limits<double>::quiet_NaN();


    result =
        wrapper.Request(invalid);


    if(
        !Expect(
            result.code ==
                WrapperResultCode::
                    INVALID_REQUEST,
            "non-finite request rejection"))
    {
        ++failures;
    }


    WrapperOperationRequest stop;

    stop.operation =
        WrapperOperation::STOP;

    stop.execute = false;


    if(
        !wrapper.SetApplicationState(
            ApplicationState::READY,
            "task finished"))
    {
        ++failures;
    }


    result =
        wrapper.Request(stop);


    if(
        !Expect(
            result.accepted &&
            !result.executed,
            "STOP dry-run allowed outside ACTIVE"))
    {
        ++failures;
    }


    const auto status =
        wrapper.Status();


    const auto status_json =
        BoosterT2WrapperFormatter::
            FormatStatus(status);


    const auto capability_json =
        BoosterT2WrapperFormatter::
            FormatCapabilities(
                wrapper.Capabilities());


    const auto result_json =
        BoosterT2WrapperFormatter::
            FormatResult(result);


    std::cout
        << status_json
        << std::endl;


    std::cout
        << capability_json
        << std::endl;


    std::cout
        << result_json
        << std::endl;


    if(
        !Expect(
            status_json.find(
                "\"initialized\":true") !=
                std::string::npos,
            "status JSON"))
    {
        ++failures;
    }


    if(
        !Expect(
            capability_json.find(
                "\"locomotion\":true") !=
                std::string::npos,
            "capability JSON"))
    {
        ++failures;
    }


    if(
        !Expect(
            !wrapper.History().empty(),
            "operation history"))
    {
        ++failures;
    }


    if(failures == 0)
    {
        std::cout
            << "[PASS] Section 33 reusable wrapper"
            << std::endl;

        return 0;
    }


    std::cout
        << "[FAIL] Section 33 failures="
        << failures
        << std::endl;


    return 1;
}
