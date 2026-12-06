# Booster T2 Section 21

## End-Effector Capability

The local Booster SDK 1.7.3 does not document the Cartesian
hand end-effector planner APIs as supported for T2.

Blocked for T2:

    MoveHandEndEffector
    MoveHandEndEffectorV2
    MoveDualHandEndEffector
    StopHandEndEffector

These methods are not used as a T2 command path.

T2-supported hand-side APIs found in the same client:

    ControlGripper
        handled in Section 22

    ControlDexterousHand
        handled in Section 23

Section 21 therefore implements a capability/guard layer rather
than attempting unsupported Cartesian motion.

No fallback is permitted through:

    LowCmd
    rt/joint_ctrl
    ArmController
    UpperBodyCustomControl
    custom joint controller

Real probe is STATUS ONLY and sends zero commands.

