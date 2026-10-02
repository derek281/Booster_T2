# Booster T2 Section 15

## Turning / Yaw Locomotion

Official high-level API:

    B1LocoClient::Move(vx, vy, vyaw)

Section 15 isolates yaw:

    vx = 0
    vy = 0
    vyaw != 0

Development mapping:

    +vyaw -> intended LEFT / CCW
    -vyaw -> intended RIGHT / CW

The physical direction mapping must be validated on the real T2.

Development test yaw rate:

    |vyaw| = 0.20 rad/s

Development duration:

    1000 ms

These are application test values.
They are not claimed as Booster T2 hardware limits.

Every turn is followed by:

    Move(0, 0, 0)

The real probe returns to:

    RobotMode::kPrepare

No LowCmd.
No rt/joint_ctrl.
No custom gait.
No WBC.
No MPC.
No ZMP controller.

