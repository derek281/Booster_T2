#pragma once

#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2
{

enum class ReplayChannel
{
    IMU = 0,
    ODOMETRY,
    LOW_LEVEL_STATE,
    REMOTE_CONTROLLER,
    POSTURE_STATE,
    ARM_STATE,
    HEAD_STATE,
    BATTERY_STATE,
    SYSTEM_HEALTH,
    MODE_STATUS,
    KEYBOARD_TELEOP,
    GAMEPAD_TELEOP,
    LOCOMOTION_SUPERVISOR,
    ACTION_VALIDATION,
    ACTION_SEQUENCE,
    TRAINED_TRAJECTORY,
    GENERIC
};


struct ReplayFrame
{
    std::uint64_t sequence = 0;

    std::uint64_t timestamp = 0;

    ReplayChannel channel =
        ReplayChannel::GENERIC;

    /*
     * Original Section 30 source string is preserved.
     */
    std::string source;

    /*
     * Original Section 30 JSON payload object is preserved.
     */
    std::string payload;
};


struct ReplayArtifact
{
    std::string replay_file_path;

    /*
     * Optional replay metadata.
     * Section 30 JSONL itself does not contain session_id/robot_id.
     */
    std::string session_id;

    std::string robot_id;

    std::uint64_t timestamp_start = 0;

    std::uint64_t timestamp_end = 0;

    std::uint64_t frame_count = 0;

    std::vector<ReplayChannel> channels;
};


const char* ReplayChannelName(
    ReplayChannel channel
);


ReplayChannel ReplayChannelFromSource(
    const std::string& source
);


}
