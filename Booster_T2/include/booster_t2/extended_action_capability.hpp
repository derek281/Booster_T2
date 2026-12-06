#pragma once

#include <string>
#include <vector>

namespace booster_t2 {

enum class ExtendedAction
{
    WAVE_HAND,
    HANDSHAKE,
    HAND_ON_CHEST_GREETING,
    WHOLE_BODY_DANCE,

    LIE_DOWN,

    GET_UP_V1,
    GET_UP_V2,
    GET_UP_WITH_MODE_WALKING_V1,
    GET_UP_WITH_MODE_SOCCER,

    LOAD_CUSTOM_TRAINED_TRAJ,
    ACTIVATE_CUSTOM_TRAINED_TRAJ,
    UNLOAD_CUSTOM_TRAINED_TRAJ,
    GET_TRAINED_TRAJ_STATUS,

    RECORD_TRAJECTORY,
    REPLAY_TRAJECTORY,

    DANCE,

    SHOOT,
    VISUAL_KICK,

    ENTER_WBC_GAIT,
    EXIT_WBC_GAIT,

    LION_DANCE_PREPARE,
    LION_DANCE_START,
    LION_DANCE_MOVE,

    UPPER_BODY_CUSTOM_CONTROL,

    MOVE_HAND_END_EFFECTOR,
    MOVE_DUAL_HAND_END_EFFECTOR,
    STOP_HAND_END_EFFECTOR,

    HEAD_CONTROL,
    GRIPPER_CONTROL,
    DEXTEROUS_HAND_CONTROL,
    LOCOMOTION_MOVE
};

enum class ActionCapabilityState
{
    ALREADY_IMPLEMENTED,
    T2_SUPPORTED,
    T2_SUPPORTED_REQUIRES_ARTIFACT,
    CONFIGURATION_DEPENDENT,
    NOT_T2_SUPPORTED,
    EXCLUDED_BY_POLICY,
    COVERED_OTHER_SECTION
};

struct ExtendedActionCapability
{
    ExtendedAction action;

    ActionCapabilityState state;

    std::string sdk_method;
    std::string detail;

    bool executable_in_section24 = false;
};

const char* extendedActionToString(
    ExtendedAction action);

const char* actionCapabilityStateToString(
    ActionCapabilityState state);

std::vector<ExtendedActionCapability>
makeT2ExtendedActionCatalog();

const ExtendedActionCapability*
findExtendedActionCapability(
    const std::vector<ExtendedActionCapability>& catalog,
    ExtendedAction action);

}  // namespace booster_t2
