#pragma once

#include <cstdint>
#include <string>
#include <vector>

#include "booster_t2/extended_action_capability.hpp"

namespace booster_t2 {

enum class ActionSequenceStatus
{
    IDLE = 0,
    READY,
    RUNNING,
    COMPLETED,

    BLOCKED_VALIDATION,
    FAILED_EXECUTION,
    FAILED_TIMEOUT,
    FAILED_SEQUENCE
};

struct ActionSequenceStep
{
    std::string name;

    ExtendedAction action =
        ExtendedAction::WAVE_HAND;

    std::uint32_t timeout_ms = 5000;

    bool requires_artifact = false;
    bool requires_trajectory_id = false;
    bool requires_configuration = false;
};

struct ActionSequenceDefinition
{
    std::string name;

    std::vector<ActionSequenceStep> steps;
};

struct ActionSequenceStepResult
{
    std::size_t index = 0;

    std::string name;

    ExtendedAction action =
        ExtendedAction::WAVE_HAND;

    bool validation_passed = false;
    bool execution_attempted = false;
    bool execution_succeeded = false;

    std::string reason;
};

struct ActionSequenceResult
{
    ActionSequenceStatus status =
        ActionSequenceStatus::IDLE;

    std::string sequence_name;

    std::size_t completed_steps = 0;

    std::vector<ActionSequenceStepResult>
        steps;

    std::string reason;
};

const char* actionSequenceStatusToString(
    ActionSequenceStatus status);

ActionSequenceDefinition
makeDemoActionSequence();

}  // namespace booster_t2
