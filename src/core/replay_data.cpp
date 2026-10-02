#include "booster_t2/replay_data.hpp"


namespace booster_t2
{


const char*
ReplayChannelName(
    ReplayChannel channel
)
{
    switch(channel)
    {
        case ReplayChannel::IMU:
            return "IMU";

        case ReplayChannel::ODOMETRY:
            return "ODOMETRY";

        case ReplayChannel::LOW_LEVEL_STATE:
            return "LOW_LEVEL_STATE";

        case ReplayChannel::REMOTE_CONTROLLER:
            return "REMOTE_CONTROLLER";

        case ReplayChannel::POSTURE_STATE:
            return "POSTURE_STATE";

        case ReplayChannel::ARM_STATE:
            return "ARM_STATE";

        case ReplayChannel::HEAD_STATE:
            return "HEAD_STATE";

        case ReplayChannel::BATTERY_STATE:
            return "BATTERY_STATE";

        case ReplayChannel::SYSTEM_HEALTH:
            return "SYSTEM_HEALTH";

        case ReplayChannel::MODE_STATUS:
            return "MODE_STATUS";

        case ReplayChannel::KEYBOARD_TELEOP:
            return "KEYBOARD_TELEOP";

        case ReplayChannel::GAMEPAD_TELEOP:
            return "GAMEPAD_TELEOP";

        case ReplayChannel::LOCOMOTION_SUPERVISOR:
            return "LOCOMOTION_SUPERVISOR";

        case ReplayChannel::ACTION_VALIDATION:
            return "ACTION_VALIDATION";

        case ReplayChannel::ACTION_SEQUENCE:
            return "ACTION_SEQUENCE";

        case ReplayChannel::TRAINED_TRAJECTORY:
            return "TRAINED_TRAJECTORY";

        case ReplayChannel::GENERIC:
            return "GENERIC";
    }

    return "UNKNOWN";
}


ReplayChannel
ReplayChannelFromSource(
    const std::string& source
)
{
    if(source == "imu")
        return ReplayChannel::IMU;

    if(source == "odometry")
        return ReplayChannel::ODOMETRY;

    if(source == "low_level_state")
        return ReplayChannel::LOW_LEVEL_STATE;

    if(source == "remote_controller")
        return ReplayChannel::REMOTE_CONTROLLER;

    if(source == "posture_state")
        return ReplayChannel::POSTURE_STATE;

    if(source == "arm_state")
        return ReplayChannel::ARM_STATE;

    if(source == "head_state")
        return ReplayChannel::HEAD_STATE;

    if(source == "battery_state")
        return ReplayChannel::BATTERY_STATE;

    if(source == "system_health")
        return ReplayChannel::SYSTEM_HEALTH;

    if(source == "mode_status")
        return ReplayChannel::MODE_STATUS;

    if(source == "keyboard_teleop")
        return ReplayChannel::KEYBOARD_TELEOP;

    if(source == "gamepad_teleop")
        return ReplayChannel::GAMEPAD_TELEOP;

    if(source == "locomotion_supervisor")
        return ReplayChannel::LOCOMOTION_SUPERVISOR;

    if(source == "action_validation")
        return ReplayChannel::ACTION_VALIDATION;

    if(source == "action_sequence")
        return ReplayChannel::ACTION_SEQUENCE;

    if(source == "trained_trajectory")
        return ReplayChannel::TRAINED_TRAJECTORY;

    return ReplayChannel::GENERIC;
}


}
