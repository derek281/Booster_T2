# Booster T2 Section 19

## Read-Only Arm State

T2 verified joint layout:

    JointIndexWith7DofArm
    total joint count = 29

Left arm:

    2  LeftShoulderPitch
    3  LeftShoulderRoll
    4  LeftElbowPitch
    5  LeftElbowYaw
    6  LeftWristPitch
    7  LeftWristYaw
    8  LeftHandRoll

Right arm:

    9   RightShoulderPitch
    10  RightShoulderRoll
    11  RightElbowPitch
    12  RightElbowYaw
    13  RightWristPitch
    14  RightWristYaw
    15  RightHandRoll

Arm state is extracted from:

    rt/low_state

Section 19 exposes the MotorState fields already used in
Section 08:

    dq
    ddq
    tau_est

Physical units are intentionally not asserted in Section 19 because
the inspection output did not establish them.

This section is READ ONLY.

Forbidden/unused:

    rt/joint_ctrl publisher
    arm_controller ControlArm()
    low-level motor commands
    custom arm controller

