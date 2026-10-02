#pragma once

#include <cstddef>
#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2 {

enum class ArmSide
{
    LEFT = 0,
    RIGHT
};

enum class ArmStateHealth
{
    UNKNOWN = 0,
    OK,
    STALE,
    DISCONNECTED,
    INVALID
};

const char* armSideToString(
    ArmSide side);

const char* armStateHealthToString(
    ArmStateHealth health);

struct ArmJointState
{
    std::size_t joint_index = 0;

    std::string name;

    /*
     * These names intentionally match the Booster
     * MotorState accessors already used in Section 08.
     *
     * Physical units are NOT asserted in Section 19.
     */
    double dq = 0.0;
    double ddq = 0.0;
    double tau_est = 0.0;

    bool valid = false;
};

struct ArmState
{
    bool connected = false;
    bool valid = false;

    uint64_t sequence = 0;
    uint64_t timestamp_ns = 0;
    uint64_t age_ns = 0;

    ArmStateHealth health =
        ArmStateHealth::UNKNOWN;

    std::vector<ArmJointState> left;
    std::vector<ArmJointState> right;

    std::string source;
    std::string message;
};

constexpr std::size_t kT2ArmJointCountPerSide = 7;
constexpr std::size_t kT2ArmJointCountTotal = 14;
constexpr std::size_t kT2JointCount = 29;

}  // namespace booster_t2
