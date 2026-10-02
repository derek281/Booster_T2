#include "booster_t2/action_sequence.hpp"

namespace booster_t2 {

const char*
actionSequenceStatusToString(
    ActionSequenceStatus status)
{
    switch (status)
    {
        case ActionSequenceStatus::IDLE:
            return "IDLE";

        case ActionSequenceStatus::READY:
            return "READY";

        case ActionSequenceStatus::RUNNING:
            return "RUNNING";

        case ActionSequenceStatus::COMPLETED:
            return "COMPLETED";

        case ActionSequenceStatus::
            BLOCKED_VALIDATION:
            return "BLOCKED_VALIDATION";

        case ActionSequenceStatus::
            FAILED_EXECUTION:
            return "FAILED_EXECUTION";

        case ActionSequenceStatus::
            FAILED_TIMEOUT:
            return "FAILED_TIMEOUT";

        case ActionSequenceStatus::
            FAILED_SEQUENCE:
            return "FAILED_SEQUENCE";
    }

    return "UNKNOWN";
}

ActionSequenceDefinition
makeDemoActionSequence()
{
    ActionSequenceDefinition sequence;

    sequence.name =
        "t2_demo_sequence";

    sequence.steps = {
        {
            "wave",
            ExtendedAction::WAVE_HAND,
            5000,
            false,
            false,
            false
        },
        {
            "greeting",
            ExtendedAction::
                HAND_ON_CHEST_GREETING,
            5000,
            false,
            false,
            false
        },
        {
            "charleston",
            ExtendedAction::
                WHOLE_BODY_DANCE,
            15000,
            false,
            false,
            false
        }
    };

    return sequence;
}

}  // namespace booster_t2
