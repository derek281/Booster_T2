#include "booster_t2/extended_action_capability.hpp"

namespace booster_t2 {

const char*
extendedActionToString(
    ExtendedAction action)
{
    switch (action)
    {
        case ExtendedAction::WAVE_HAND:
            return "WAVE_HAND";

        case ExtendedAction::HANDSHAKE:
            return "HANDSHAKE";

        case ExtendedAction::HAND_ON_CHEST_GREETING:
            return "HAND_ON_CHEST_GREETING";

        case ExtendedAction::WHOLE_BODY_DANCE:
            return "WHOLE_BODY_DANCE";

        case ExtendedAction::LIE_DOWN:
            return "LIE_DOWN";

        case ExtendedAction::GET_UP_V1:
            return "GET_UP_V1";

        case ExtendedAction::GET_UP_V2:
            return "GET_UP_V2";

        case ExtendedAction::GET_UP_WITH_MODE_WALKING_V1:
            return "GET_UP_WITH_MODE_WALKING_V1";

        case ExtendedAction::GET_UP_WITH_MODE_SOCCER:
            return "GET_UP_WITH_MODE_SOCCER";

        case ExtendedAction::LOAD_CUSTOM_TRAINED_TRAJ:
            return "LOAD_CUSTOM_TRAINED_TRAJ";

        case ExtendedAction::ACTIVATE_CUSTOM_TRAINED_TRAJ:
            return "ACTIVATE_CUSTOM_TRAINED_TRAJ";

        case ExtendedAction::UNLOAD_CUSTOM_TRAINED_TRAJ:
            return "UNLOAD_CUSTOM_TRAINED_TRAJ";

        case ExtendedAction::GET_TRAINED_TRAJ_STATUS:
            return "GET_TRAINED_TRAJ_STATUS";

        case ExtendedAction::RECORD_TRAJECTORY:
            return "RECORD_TRAJECTORY";

        case ExtendedAction::REPLAY_TRAJECTORY:
            return "REPLAY_TRAJECTORY";

        case ExtendedAction::DANCE:
            return "DANCE";

        case ExtendedAction::SHOOT:
            return "SHOOT";

        case ExtendedAction::VISUAL_KICK:
            return "VISUAL_KICK";

        case ExtendedAction::ENTER_WBC_GAIT:
            return "ENTER_WBC_GAIT";

        case ExtendedAction::EXIT_WBC_GAIT:
            return "EXIT_WBC_GAIT";

        case ExtendedAction::LION_DANCE_PREPARE:
            return "LION_DANCE_PREPARE";

        case ExtendedAction::LION_DANCE_START:
            return "LION_DANCE_START";

        case ExtendedAction::LION_DANCE_MOVE:
            return "LION_DANCE_MOVE";

        case ExtendedAction::UPPER_BODY_CUSTOM_CONTROL:
            return "UPPER_BODY_CUSTOM_CONTROL";

        case ExtendedAction::MOVE_HAND_END_EFFECTOR:
            return "MOVE_HAND_END_EFFECTOR";

        case ExtendedAction::MOVE_DUAL_HAND_END_EFFECTOR:
            return "MOVE_DUAL_HAND_END_EFFECTOR";

        case ExtendedAction::STOP_HAND_END_EFFECTOR:
            return "STOP_HAND_END_EFFECTOR";

        case ExtendedAction::HEAD_CONTROL:
            return "HEAD_CONTROL";

        case ExtendedAction::GRIPPER_CONTROL:
            return "GRIPPER_CONTROL";

        case ExtendedAction::DEXTEROUS_HAND_CONTROL:
            return "DEXTEROUS_HAND_CONTROL";

        case ExtendedAction::LOCOMOTION_MOVE:
            return "LOCOMOTION_MOVE";
    }

    return "UNKNOWN";
}

const char*
actionCapabilityStateToString(
    ActionCapabilityState state)
{
    switch (state)
    {
        case ActionCapabilityState::ALREADY_IMPLEMENTED:
            return "ALREADY_IMPLEMENTED";

        case ActionCapabilityState::T2_SUPPORTED:
            return "T2_SUPPORTED";

        case ActionCapabilityState::
            T2_SUPPORTED_REQUIRES_ARTIFACT:
            return "T2_SUPPORTED_REQUIRES_ARTIFACT";

        case ActionCapabilityState::
            CONFIGURATION_DEPENDENT:
            return "CONFIGURATION_DEPENDENT";

        case ActionCapabilityState::
            NOT_T2_SUPPORTED:
            return "NOT_T2_SUPPORTED";

        case ActionCapabilityState::
            EXCLUDED_BY_POLICY:
            return "EXCLUDED_BY_POLICY";

        case ActionCapabilityState::
            COVERED_OTHER_SECTION:
            return "COVERED_OTHER_SECTION";
    }

    return "UNKNOWN";
}

std::vector<ExtendedActionCapability>
makeT2ExtendedActionCatalog()
{
    using A = ExtendedAction;
    using S = ActionCapabilityState;

    return {
        {
            A::WAVE_HAND,
            S::ALREADY_IMPLEMENTED,
            "B1LocoClient::WaveHand",
            "Section 20. T2 start-only behavior already modeled.",
            false
        },
        {
            A::HANDSHAKE,
            S::ALREADY_IMPLEMENTED,
            "B1LocoClient::Handshake",
            "Section 20.",
            false
        },
        {
            A::HAND_ON_CHEST_GREETING,
            S::ALREADY_IMPLEMENTED,
            "B1LocoClient::HandOnChestGreeting",
            "Section 20. T2-specific action.",
            false
        },
        {
            A::WHOLE_BODY_DANCE,
            S::ALREADY_IMPLEMENTED,
            "B1LocoClient::WholeBodyDance",
            "Section 20. T2 IDs BowAndArrow and CharlestonDance.",
            false
        },

        {
            A::LIE_DOWN,
            S::T2_SUPPORTED,
            "B1LocoClient::LieDown",
            "SDK documents a model-specific T2 trajectory.",
            false
        },

        {
            A::GET_UP_V1,
            S::T2_SUPPORTED,
            "B1LocoClient::GetUp",
            "GetUpVersion::kV1 supports T2.",
            false
        },
        {
            A::GET_UP_V2,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::GetUp",
            "GetUpVersion::kV2 is K1-only.",
            false
        },
        {
            A::GET_UP_WITH_MODE_WALKING_V1,
            S::T2_SUPPORTED,
            "B1LocoClient::GetUpWithMode",
            "T2 supports kV1 with walking target mode.",
            false
        },
        {
            A::GET_UP_WITH_MODE_SOCCER,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::GetUpWithMode",
            "Soccer mode is disabled on T2.",
            false
        },

        {
            A::LOAD_CUSTOM_TRAINED_TRAJ,
            S::T2_SUPPORTED_REQUIRES_ARTIFACT,
            "B1LocoClient::LoadCustomTrainedTraj",
            "K1/T2 supported. Requires valid trained trajectory/model files and model parameters.",
            false
        },
        {
            A::ACTIVATE_CUSTOM_TRAINED_TRAJ,
            S::T2_SUPPORTED_REQUIRES_ARTIFACT,
            "B1LocoClient::ActivateCustomTrainedTraj",
            "K1/T2 supported. Requires a valid service-assigned trajectory ID.",
            false
        },
        {
            A::UNLOAD_CUSTOM_TRAINED_TRAJ,
            S::T2_SUPPORTED_REQUIRES_ARTIFACT,
            "B1LocoClient::UnloadCustomTrainedTraj",
            "K1/T2 supported. Requires a valid loaded trajectory ID.",
            false
        },
        {
            A::GET_TRAINED_TRAJ_STATUS,
            S::T2_SUPPORTED,
            "B1LocoClient::GetTrainedTrajStatus",
            "Read-only trained-trajectory status query.",
            false
        },

        {
            A::RECORD_TRAJECTORY,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::RecordTrajectory",
            "SDK explicitly lists K1/T1 only.",
            false
        },
        {
            A::REPLAY_TRAJECTORY,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::ReplayTrajectory",
            "SDK explicitly lists K1/T1 only.",
            false
        },

        {
            A::DANCE,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::Dance",
            "Upper-body Dance API is K1/T1. T2 uses model-specific WholeBodyDance IDs.",
            false
        },

        {
            A::SHOOT,
            S::CONFIGURATION_DEPENDENT,
            "B1LocoClient::Shoot",
            "No model-name gate; requires reachable configured motion.",
            false
        },
        {
            A::VISUAL_KICK,
            S::CONFIGURATION_DEPENDENT,
            "B1LocoClient::VisualKick",
            "Configuration-dependent motion path.",
            false
        },

        {
            A::ENTER_WBC_GAIT,
            S::CONFIGURATION_DEPENDENT,
            "B1LocoClient::EnterWBCGait",
            "No model-name gate; current factory path is primarily K1.",
            false
        },
        {
            A::EXIT_WBC_GAIT,
            S::CONFIGURATION_DEPENDENT,
            "B1LocoClient::ExitWBCGait",
            "No model-name gate; current factory path is primarily K1.",
            false
        },

        {
            A::LION_DANCE_PREPARE,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::LionDancePrepare",
            "SDK identifies current lion-dance capability as K1.",
            false
        },
        {
            A::LION_DANCE_START,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::LionDanceStart",
            "SDK identifies current lion-dance capability as K1.",
            false
        },
        {
            A::LION_DANCE_MOVE,
            S::NOT_T2_SUPPORTED,
            "B1LocoClient::LionDanceMove",
            "SDK identifies current lion-dance capability as K1.",
            false
        },

        {
            A::UPPER_BODY_CUSTOM_CONTROL,
            S::EXCLUDED_BY_POLICY,
            "B1LocoClient::UpperBodyCustomControl",
            "SDK supports T2 but requires matching low-level model-specific joint commands; excluded by project architecture.",
            false
        },

        {
            A::MOVE_HAND_END_EFFECTOR,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::MoveHandEndEffector / V2",
            "Section 21: blocked for T2.",
            false
        },
        {
            A::MOVE_DUAL_HAND_END_EFFECTOR,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::MoveDualHandEndEffector",
            "Section 21: blocked for T2.",
            false
        },
        {
            A::STOP_HAND_END_EFFECTOR,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::StopHandEndEffector",
            "Section 21: blocked for T2.",
            false
        },

        {
            A::HEAD_CONTROL,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::RotateHead*",
            "Section 18.",
            false
        },
        {
            A::GRIPPER_CONTROL,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::ControlGripper",
            "Section 22.",
            false
        },
        {
            A::DEXTEROUS_HAND_CONTROL,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::ControlDexterousHand",
            "Section 23.",
            false
        },
        {
            A::LOCOMOTION_MOVE,
            S::COVERED_OTHER_SECTION,
            "B1LocoClient::Move",
            "Sections 13-17.",
            false
        }
    };
}

const ExtendedActionCapability*
findExtendedActionCapability(
    const std::vector<ExtendedActionCapability>& catalog,
    ExtendedAction action)
{
    for (const auto& item : catalog)
    {
        if (item.action == action)
        {
            return &item;
        }
    }

    return nullptr;
}

}  // namespace booster_t2
