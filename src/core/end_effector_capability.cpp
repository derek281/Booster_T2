#include "booster_t2/end_effector_capability.hpp"

namespace booster_t2 {

const char*
endEffectorOperationToString(
    EndEffectorOperation operation)
{
    switch (operation)
    {
        case EndEffectorOperation::NONE:
            return "NONE";

        case EndEffectorOperation::
            SINGLE_HAND_CARTESIAN_MOVE:
            return "SINGLE_HAND_CARTESIAN_MOVE";

        case EndEffectorOperation::
            DUAL_HAND_CARTESIAN_MOVE:
            return "DUAL_HAND_CARTESIAN_MOVE";

        case EndEffectorOperation::
            STOP_CARTESIAN_MOVE:
            return "STOP_CARTESIAN_MOVE";

        case EndEffectorOperation::
            GRIPPER_CONTROL:
            return "GRIPPER_CONTROL";

        case EndEffectorOperation::
            DEXTEROUS_HAND_CONTROL:
            return "DEXTEROUS_HAND_CONTROL";
    }

    return "UNKNOWN";
}

const char*
endEffectorSupportToString(
    EndEffectorSupport support)
{
    switch (support)
    {
        case EndEffectorSupport::UNKNOWN:
            return "UNKNOWN";

        case EndEffectorSupport::SUPPORTED_T2:
            return "SUPPORTED_T2";

        case EndEffectorSupport::UNSUPPORTED_T2:
            return "UNSUPPORTED_T2";

        case EndEffectorSupport::
            DEFERRED_TO_SECTION_22:
            return "DEFERRED_TO_SECTION_22";

        case EndEffectorSupport::
            DEFERRED_TO_SECTION_23:
            return "DEFERRED_TO_SECTION_23";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
