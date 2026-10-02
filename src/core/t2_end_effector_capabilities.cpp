#include "booster_t2/t2_end_effector_capabilities.hpp"

namespace booster_t2 {

EndEffectorCapability
T2EndEffectorCapabilities::query(
    EndEffectorOperation operation) const
{
    EndEffectorCapability result;

    result.operation = operation;

    switch (operation)
    {
        case EndEffectorOperation::
            SINGLE_HAND_CARTESIAN_MOVE:
        {
            result.support =
                EndEffectorSupport::UNSUPPORTED_T2;

            result.command_allowed = false;

            result.sdk_method =
                "MoveHandEndEffector / "
                "MoveHandEndEffectorV2";

            result.reason =
                "SDK 1.7.3 documents Cartesian "
                "hand end-effector motion for K1/T1, "
                "not T2.";

            return result;
        }

        case EndEffectorOperation::
            DUAL_HAND_CARTESIAN_MOVE:
        {
            result.support =
                EndEffectorSupport::UNSUPPORTED_T2;

            result.command_allowed = false;

            result.sdk_method =
                "MoveDualHandEndEffector";

            result.reason =
                "SDK 1.7.3 documents dual-hand "
                "Cartesian motion for K1/T1, not T2.";

            return result;
        }

        case EndEffectorOperation::
            STOP_CARTESIAN_MOVE:
        {
            result.support =
                EndEffectorSupport::UNSUPPORTED_T2;

            result.command_allowed = false;

            result.sdk_method =
                "StopHandEndEffector";

            result.reason =
                "StopHandEndEffector belongs to the "
                "K1/T1 Cartesian planner path.";

            return result;
        }

        case EndEffectorOperation::
            GRIPPER_CONTROL:
        {
            result.support =
                EndEffectorSupport::
                    DEFERRED_TO_SECTION_22;

            result.command_allowed = false;

            result.sdk_method =
                "ControlGripper";

            result.reason =
                "T2-supported but intentionally "
                "implemented in Section 22.";

            return result;
        }

        case EndEffectorOperation::
            DEXTEROUS_HAND_CONTROL:
        {
            result.support =
                EndEffectorSupport::
                    DEFERRED_TO_SECTION_23;

            result.command_allowed = false;

            result.sdk_method =
                "ControlDexterousHand";

            result.reason =
                "T2-supported but intentionally "
                "implemented in Section 23.";

            return result;
        }

        case EndEffectorOperation::NONE:
        default:
        {
            result.support =
                EndEffectorSupport::UNKNOWN;

            result.command_allowed = false;

            result.reason =
                "No operation selected.";

            return result;
        }
    }
}

}  // namespace booster_t2
