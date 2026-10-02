#include "booster_t2/action_validator.hpp"

namespace booster_t2 {

ActionValidationResult
ActionValidator::validate(
    const ActionValidationRequest& request) const
{
    ActionValidationResult result;

    result.action = request.action;

    const auto catalog =
        makeT2ExtendedActionCatalog();

    const auto* capability =
        findExtendedActionCapability(
            catalog,
            request.action);

    if (capability == nullptr)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_UNSUPPORTED_T2;

        result.reason =
            "Action not present in T2 capability catalog";

        return result;
    }

    result.capability_state =
        capability->state;

    result.sdk_method =
        capability->sdk_method;

    switch (capability->state)
    {
        case ActionCapabilityState::
            NOT_T2_SUPPORTED:
        {
            result.status =
                ActionValidationStatus::
                    BLOCKED_UNSUPPORTED_T2;

            result.reason =
                "Capability catalog marks action as not supported on T2";

            return result;
        }

        case ActionCapabilityState::
            EXCLUDED_BY_POLICY:
        {
            result.status =
                ActionValidationStatus::
                    BLOCKED_POLICY;

            result.reason =
                "Action excluded by Booster T2 project architecture";

            return result;
        }

        case ActionCapabilityState::
            COVERED_OTHER_SECTION:
        {
            result.status =
                ActionValidationStatus::
                    BLOCKED_ALREADY_COVERED;

            result.reason =
                "Action belongs to a dedicated project section";

            return result;
        }

        case ActionCapabilityState::
            ALREADY_IMPLEMENTED:
        case ActionCapabilityState::
            T2_SUPPORTED:
        case ActionCapabilityState::
            T2_SUPPORTED_REQUIRES_ARTIFACT:
        case ActionCapabilityState::
            CONFIGURATION_DEPENDENT:
            break;
    }

    if (
        !request.hardware_enabled ||
        !request.commands_enabled)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_COMMANDS_DISABLED;

        result.reason =
            "Hardware or command execution disabled";

        return result;
    }

    if (!request.explicit_execute)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_EXECUTE_NOT_CONFIRMED;

        result.reason =
            "Explicit execute confirmation required";

        return result;
    }

    if (!request.service_available)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_SERVICE_UNAVAILABLE;

        result.reason =
            "B1LocoClient service unavailable";

        return result;
    }

    if (!request.mode_known)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_MODE_UNKNOWN;

        result.reason =
            "Robot mode has not been confirmed";

        return result;
    }

    if (!request.mode_acceptable)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_MODE_UNACCEPTABLE;

        result.reason =
            "Current mode not accepted for requested action";

        return result;
    }

    if (
        capability->state ==
        ActionCapabilityState::
            T2_SUPPORTED_REQUIRES_ARTIFACT)
    {
        if (
            request.action ==
            ExtendedAction::
                LOAD_CUSTOM_TRAINED_TRAJ &&
            !request.artifact_available)
        {
            result.status =
                ActionValidationStatus::
                    BLOCKED_MISSING_ARTIFACT;

            result.reason =
                "Custom trained trajectory artifact required";

            return result;
        }

        if (
            (
                request.action ==
                    ExtendedAction::
                        ACTIVATE_CUSTOM_TRAINED_TRAJ ||
                request.action ==
                    ExtendedAction::
                        UNLOAD_CUSTOM_TRAINED_TRAJ
            ) &&
            !request.trajectory_id_available)
        {
            result.status =
                ActionValidationStatus::
                    BLOCKED_MISSING_TID;

            result.reason =
                "Service-assigned trajectory ID required";

            return result;
        }
    }

    if (
        capability->state ==
            ActionCapabilityState::
                CONFIGURATION_DEPENDENT &&
        !request.configuration_verified)
    {
        result.status =
            ActionValidationStatus::
                BLOCKED_CONFIGURATION_UNVERIFIED;

        result.reason =
            "Underlying factory motion/configuration not verified";

        return result;
    }

    result.status =
        ActionValidationStatus::AUTHORIZED;

    result.authorized = true;

    result.reason =
        "Action request passed application validation";

    return result;
}

}  // namespace booster_t2
