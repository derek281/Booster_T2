#pragma once

#include <cstdint>
#include <functional>
#include <string>
#include <vector>

#include "booster_t2/application_state_machine.hpp"


namespace booster_t2
{


enum class WrapperOperation
{
    STOP = 0,
    POSTURE,
    LOCOMOTION,
    BUILTIN_ACTION,
    HEAD,
    GRIPPER,
    DEXTEROUS_HAND
};


enum class WrapperResultCode
{
    SUCCESS = 0,
    NOT_INITIALIZED,
    APPLICATION_STATE_REJECTED,
    EXECUTION_DISABLED,
    BACKEND_UNAVAILABLE,
    INVALID_REQUEST,
    BACKEND_REJECTED
};


struct WrapperCapabilities
{
    bool read_only_state = true;

    bool posture = false;

    bool locomotion = false;

    bool builtin_action = false;

    bool head = false;

    bool gripper = false;

    bool dexterous_hand = false;
};


struct WrapperStatusSnapshot
{
    bool initialized = false;

    bool execution_enabled = false;

    ApplicationState application_state =
        ApplicationState::STARTUP;

    std::string backend_name;

    std::uint64_t operation_count = 0;
};


struct WrapperOperationRequest
{
    WrapperOperation operation =
        WrapperOperation::STOP;

    std::string name;

    double value_a = 0.0;

    double value_b = 0.0;

    double value_c = 0.0;

    std::uint32_t duration_ms = 0;

    bool execute = false;
};


struct WrapperOperationResult
{
    std::uint64_t sequence = 0;

    WrapperOperation operation =
        WrapperOperation::STOP;

    WrapperResultCode code =
        WrapperResultCode::INVALID_REQUEST;

    bool accepted = false;

    bool executed = false;

    std::string reason;
};


using WrapperBackend =
    std::function<
        bool(
            const WrapperOperationRequest& request,
            std::string& reason
        )
    >;


class BoosterT2Wrapper
{

public:

    BoosterT2Wrapper();


    bool Initialize(
        const std::string& backend_name = "unbound"
    );


    bool SetExecutionEnabled(
        bool enabled
    );


    bool ExecutionEnabled() const;


    bool SetApplicationState(
        ApplicationState state,
        const std::string& reason = ""
    );


    ApplicationState ApplicationStateValue() const;


    void SetCapabilities(
        const WrapperCapabilities& capabilities
    );


    const WrapperCapabilities&
    Capabilities() const;


    void SetBackend(
        WrapperOperation operation,
        WrapperBackend backend
    );


    WrapperOperationResult Request(
        const WrapperOperationRequest& request
    );


    WrapperStatusSnapshot Status() const;


    const std::vector<WrapperOperationResult>&
    History() const;


    bool Initialized() const;


    const std::string&
    BackendName() const;


    static const char*
    OperationName(
        WrapperOperation operation
    );


    static const char*
    ResultCodeName(
        WrapperResultCode code
    );


private:

    bool CapabilityAvailable(
        WrapperOperation operation
    ) const;


    WrapperBackend*
    BackendFor(
        WrapperOperation operation
    );


    WrapperOperationResult MakeResult(
        WrapperOperation operation,
        WrapperResultCode code,
        bool accepted,
        bool executed,
        const std::string& reason
    );


    bool initialized_ = false;

    bool execution_enabled_ = false;


    std::string backend_name_ =
        "unbound";


    WrapperCapabilities capabilities_;


    ApplicationStateMachine
        application_state_machine_;


    WrapperBackend stop_backend_;

    WrapperBackend posture_backend_;

    WrapperBackend locomotion_backend_;

    WrapperBackend builtin_action_backend_;

    WrapperBackend head_backend_;

    WrapperBackend gripper_backend_;

    WrapperBackend dexterous_hand_backend_;


    std::uint64_t operation_sequence_ = 0;


    std::vector<WrapperOperationResult>
        history_;

};


}
