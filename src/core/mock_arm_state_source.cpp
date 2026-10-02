#include "booster_t2/mock_arm_state_source.hpp"

#include "booster_t2/t2_arm_joint_map.hpp"

namespace booster_t2 {

bool MockArmStateSource::read(
    ArmState& state)
{
    state = ArmState{};

    state.connected = true;
    state.valid = true;

    state.sequence = 1;
    state.timestamp_ns = 1000000000ULL;

    state.health =
        ArmStateHealth::OK;

    state.source =
        "MockArmStateSource";

    state.message =
        "Synthetic T2 7-DOF arm state";

    state.left.reserve(7);
    state.right.reserve(7);

    for (std::size_t i = 0;
         i < kT2LeftArmJointMap.size();
         ++i)
    {
        const auto& d =
            kT2LeftArmJointMap[i];

        ArmJointState joint;

        joint.joint_index = d.index;
        joint.name = d.name;

        joint.dq =
            0.10 + static_cast<double>(i) * 0.01;

        joint.ddq =
            0.01 + static_cast<double>(i) * 0.001;

        joint.tau_est =
            1.0 + static_cast<double>(i) * 0.1;

        joint.valid = true;

        state.left.push_back(joint);
    }

    for (std::size_t i = 0;
         i < kT2RightArmJointMap.size();
         ++i)
    {
        const auto& d =
            kT2RightArmJointMap[i];

        ArmJointState joint;

        joint.joint_index = d.index;
        joint.name = d.name;

        joint.dq =
            -0.10 - static_cast<double>(i) * 0.01;

        joint.ddq =
            -0.01 - static_cast<double>(i) * 0.001;

        joint.tau_est =
            2.0 + static_cast<double>(i) * 0.1;

        joint.valid = true;

        state.right.push_back(joint);
    }

    return true;
}

}  // namespace booster_t2
