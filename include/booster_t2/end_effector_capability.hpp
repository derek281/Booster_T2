#pragma once

#include <string>

namespace booster_t2 {

enum class EndEffectorOperation
{
    NONE = 0,

    SINGLE_HAND_CARTESIAN_MOVE,
    DUAL_HAND_CARTESIAN_MOVE,
    STOP_CARTESIAN_MOVE,

    GRIPPER_CONTROL,
    DEXTEROUS_HAND_CONTROL
};

enum class EndEffectorSupport
{
    UNKNOWN = 0,

    SUPPORTED_T2,
    UNSUPPORTED_T2,
    DEFERRED_TO_SECTION_22,
    DEFERRED_TO_SECTION_23
};

struct EndEffectorCapability
{
    EndEffectorOperation operation =
        EndEffectorOperation::NONE;

    EndEffectorSupport support =
        EndEffectorSupport::UNKNOWN;

    bool command_allowed = false;

    std::string sdk_method;
    std::string reason;
};

const char* endEffectorOperationToString(
    EndEffectorOperation operation);

const char* endEffectorSupportToString(
    EndEffectorSupport support);

}  // namespace booster_t2
