#pragma once

#include <string>

#include "booster_t2/extended_action_capability.hpp"

namespace booster_t2 {

enum class ActionValidationStatus
{
    UNKNOWN = 0,

    AUTHORIZED,

    BLOCKED_UNSUPPORTED_T2,
    BLOCKED_POLICY,
    BLOCKED_ALREADY_COVERED,

    BLOCKED_COMMANDS_DISABLED,
    BLOCKED_EXECUTE_NOT_CONFIRMED,

    BLOCKED_SERVICE_UNAVAILABLE,
    BLOCKED_MODE_UNKNOWN,
    BLOCKED_MODE_UNACCEPTABLE,

    BLOCKED_MISSING_ARTIFACT,
    BLOCKED_MISSING_TID,
    BLOCKED_CONFIGURATION_UNVERIFIED
};

struct ActionValidationRequest
{
    ExtendedAction action =
        ExtendedAction::WAVE_HAND;

    bool hardware_enabled = false;
    bool commands_enabled = false;
    bool explicit_execute = false;

    bool service_available = false;

    bool mode_known = false;
    bool mode_acceptable = false;

    bool artifact_available = false;
    bool trajectory_id_available = false;

    bool configuration_verified = false;
};

struct ActionValidationResult
{
    ExtendedAction action =
        ExtendedAction::WAVE_HAND;

    ActionCapabilityState capability_state =
        ActionCapabilityState::NOT_T2_SUPPORTED;

    ActionValidationStatus status =
        ActionValidationStatus::UNKNOWN;

    bool authorized = false;

    std::string sdk_method;
    std::string reason;
};

const char* actionValidationStatusToString(
    ActionValidationStatus status);

}  // namespace booster_t2
