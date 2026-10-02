#include "booster_t2/booster_t2_wrapper.hpp"

#include <cmath>
#include <utility>


namespace booster_t2
{


BoosterT2Wrapper::BoosterT2Wrapper() = default;


bool
BoosterT2Wrapper::Initialize(
    const std::string& backend_name
)
{
    if(backend_name.empty())
    {
        return false;
    }


    backend_name_ =
        backend_name;


    initialized_ =
        true;


    execution_enabled_ =
        false;


    if(
        application_state_machine_.State() ==
        ApplicationState::STARTUP)
    {
        if(
            !application_state_machine_.TransitionTo(
                ApplicationState::IDLE,
                "wrapper initialized"))
        {
            initialized_ =
                false;

            return false;
        }
    }


    return true;
}


bool
BoosterT2Wrapper::SetExecutionEnabled(
    bool enabled
)
{
    if(!initialized_)
    {
        return false;
    }


    execution_enabled_ =
        enabled;


    return true;
}


bool
BoosterT2Wrapper::ExecutionEnabled() const
{
    return execution_enabled_;
}


bool
BoosterT2Wrapper::SetApplicationState(
    ApplicationState state,
    const std::string& reason
)
{
    if(!initialized_)
    {
        return false;
    }


    return
        application_state_machine_.TransitionTo(
            state,
            reason);
}


ApplicationState
BoosterT2Wrapper::ApplicationStateValue() const
{
    return
        application_state_machine_.State();
}


void
BoosterT2Wrapper::SetCapabilities(
    const WrapperCapabilities& capabilities
)
{
    capabilities_ =
        capabilities;
}


const WrapperCapabilities&
BoosterT2Wrapper::Capabilities() const
{
    return capabilities_;
}


void
BoosterT2Wrapper::SetBackend(
    WrapperOperation operation,
    WrapperBackend backend
)
{
    switch(operation)
    {
        case WrapperOperation::STOP:
            stop_backend_ =
                std::move(backend);
            return;

        case WrapperOperation::POSTURE:
            posture_backend_ =
                std::move(backend);
            return;

        case WrapperOperation::LOCOMOTION:
            locomotion_backend_ =
                std::move(backend);
            return;

        case WrapperOperation::BUILTIN_ACTION:
            builtin_action_backend_ =
                std::move(backend);
            return;

        case WrapperOperation::HEAD:
            head_backend_ =
                std::move(backend);
            return;

        case WrapperOperation::GRIPPER:
            gripper_backend_ =
                std::move(backend);
            return;

        case WrapperOperation::DEXTEROUS_HAND:
            dexterous_hand_backend_ =
                std::move(backend);
            return;
    }
}


WrapperOperationResult
BoosterT2Wrapper::Request(
    const WrapperOperationRequest& request
)
{
    if(!initialized_)
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::NOT_INITIALIZED,
            false,
            false,
            "wrapper not initialized");
    }


    if(
        request.operation !=
            WrapperOperation::STOP &&
        application_state_machine_.State() !=
            ApplicationState::ACTIVE)
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::
                APPLICATION_STATE_REJECTED,
            false,
            false,
            "application state is not ACTIVE");
    }


    if(
        request.operation !=
            WrapperOperation::STOP &&
        !CapabilityAvailable(
            request.operation))
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::
                BACKEND_UNAVAILABLE,
            false,
            false,
            "capability unavailable");
    }


    if(
        !std::isfinite(request.value_a) ||
        !std::isfinite(request.value_b) ||
        !std::isfinite(request.value_c))
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::
                INVALID_REQUEST,
            false,
            false,
            "non-finite request value");
    }


    if(!request.execute)
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::SUCCESS,
            true,
            false,
            "validated dry-run request");
    }


    if(!execution_enabled_)
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::
                EXECUTION_DISABLED,
            false,
            false,
            "wrapper execution disabled");
    }


    WrapperBackend* backend =
        BackendFor(
            request.operation);


    if(
        backend == nullptr ||
        !(*backend))
    {
        return MakeResult(
            request.operation,
            WrapperResultCode::
                BACKEND_UNAVAILABLE,
            false,
            false,
            "operation backend unavailable");
    }


    std::string reason;


    const bool backend_ok =
        (*backend)(
            request,
            reason);


    if(!backend_ok)
    {
        if(reason.empty())
        {
            reason =
                "backend rejected request";
        }


        return MakeResult(
            request.operation,
            WrapperResultCode::
                BACKEND_REJECTED,
            false,
            false,
            reason);
    }


    if(reason.empty())
    {
        reason =
            "backend accepted request";
    }


    return MakeResult(
        request.operation,
        WrapperResultCode::SUCCESS,
        true,
        true,
        reason);
}


WrapperStatusSnapshot
BoosterT2Wrapper::Status() const
{
    WrapperStatusSnapshot status;


    status.initialized =
        initialized_;


    status.execution_enabled =
        execution_enabled_;


    status.application_state =
        application_state_machine_.State();


    status.backend_name =
        backend_name_;


    status.operation_count =
        history_.size();


    return status;
}


const std::vector<WrapperOperationResult>&
BoosterT2Wrapper::History() const
{
    return history_;
}


bool
BoosterT2Wrapper::Initialized() const
{
    return initialized_;
}


const std::string&
BoosterT2Wrapper::BackendName() const
{
    return backend_name_;
}


const char*
BoosterT2Wrapper::OperationName(
    WrapperOperation operation
)
{
    switch(operation)
    {
        case WrapperOperation::STOP:
            return "STOP";

        case WrapperOperation::POSTURE:
            return "POSTURE";

        case WrapperOperation::LOCOMOTION:
            return "LOCOMOTION";

        case WrapperOperation::BUILTIN_ACTION:
            return "BUILTIN_ACTION";

        case WrapperOperation::HEAD:
            return "HEAD";

        case WrapperOperation::GRIPPER:
            return "GRIPPER";

        case WrapperOperation::DEXTEROUS_HAND:
            return "DEXTEROUS_HAND";
    }


    return "UNKNOWN";
}


const char*
BoosterT2Wrapper::ResultCodeName(
    WrapperResultCode code
)
{
    switch(code)
    {
        case WrapperResultCode::SUCCESS:
            return "SUCCESS";

        case WrapperResultCode::NOT_INITIALIZED:
            return "NOT_INITIALIZED";

        case WrapperResultCode::
            APPLICATION_STATE_REJECTED:
            return "APPLICATION_STATE_REJECTED";

        case WrapperResultCode::
            EXECUTION_DISABLED:
            return "EXECUTION_DISABLED";

        case WrapperResultCode::
            BACKEND_UNAVAILABLE:
            return "BACKEND_UNAVAILABLE";

        case WrapperResultCode::
            INVALID_REQUEST:
            return "INVALID_REQUEST";

        case WrapperResultCode::
            BACKEND_REJECTED:
            return "BACKEND_REJECTED";
    }


    return "UNKNOWN";
}


bool
BoosterT2Wrapper::CapabilityAvailable(
    WrapperOperation operation
) const
{
    switch(operation)
    {
        case WrapperOperation::STOP:
            return true;

        case WrapperOperation::POSTURE:
            return capabilities_.posture;

        case WrapperOperation::LOCOMOTION:
            return capabilities_.locomotion;

        case WrapperOperation::BUILTIN_ACTION:
            return capabilities_.builtin_action;

        case WrapperOperation::HEAD:
            return capabilities_.head;

        case WrapperOperation::GRIPPER:
            return capabilities_.gripper;

        case WrapperOperation::DEXTEROUS_HAND:
            return capabilities_.dexterous_hand;
    }


    return false;
}


WrapperBackend*
BoosterT2Wrapper::BackendFor(
    WrapperOperation operation
)
{
    switch(operation)
    {
        case WrapperOperation::STOP:
            return &stop_backend_;

        case WrapperOperation::POSTURE:
            return &posture_backend_;

        case WrapperOperation::LOCOMOTION:
            return &locomotion_backend_;

        case WrapperOperation::BUILTIN_ACTION:
            return &builtin_action_backend_;

        case WrapperOperation::HEAD:
            return &head_backend_;

        case WrapperOperation::GRIPPER:
            return &gripper_backend_;

        case WrapperOperation::DEXTEROUS_HAND:
            return &dexterous_hand_backend_;
    }


    return nullptr;
}


WrapperOperationResult
BoosterT2Wrapper::MakeResult(
    WrapperOperation operation,
    WrapperResultCode code,
    bool accepted,
    bool executed,
    const std::string& reason
)
{
    WrapperOperationResult result;


    result.sequence =
        ++operation_sequence_;


    result.operation =
        operation;


    result.code =
        code;


    result.accepted =
        accepted;


    result.executed =
        executed;


    result.reason =
        reason;


    history_.push_back(
        result);


    return result;
}


}
