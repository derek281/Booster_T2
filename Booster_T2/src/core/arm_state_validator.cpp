#include "booster_t2/arm_state_validator.hpp"

#include <cmath>

#include "booster_t2/t2_arm_joint_map.hpp"

namespace booster_t2 {

ArmStateValidationResult
ArmStateValidator::validate(
    const ArmState& state) const
{
    ArmStateValidationResult r;

    r.connected =
        state.connected;

    r.left_count_ok =
        state.left.size() ==
        kT2LeftArmJointMap.size();

    r.right_count_ok =
        state.right.size() ==
        kT2RightArmJointMap.size();

    r.indices_ok =
        r.left_count_ok &&
        r.right_count_ok;

    r.finite = true;

    if (r.indices_ok)
    {
        for (std::size_t i = 0;
             i < state.left.size();
             ++i)
        {
            if (
                state.left[i].joint_index !=
                    kT2LeftArmJointMap[i].index)
            {
                r.indices_ok = false;
            }

            if (
                !std::isfinite(state.left[i].dq) ||
                !std::isfinite(state.left[i].ddq) ||
                !std::isfinite(state.left[i].tau_est))
            {
                r.finite = false;
            }
        }

        for (std::size_t i = 0;
             i < state.right.size();
             ++i)
        {
            if (
                state.right[i].joint_index !=
                    kT2RightArmJointMap[i].index)
            {
                r.indices_ok = false;
            }

            if (
                !std::isfinite(state.right[i].dq) ||
                !std::isfinite(state.right[i].ddq) ||
                !std::isfinite(state.right[i].tau_est))
            {
                r.finite = false;
            }
        }
    }

    r.overall_valid =
        r.connected &&
        r.left_count_ok &&
        r.right_count_ok &&
        r.indices_ok &&
        r.finite;

    return r;
}

}  // namespace booster_t2
