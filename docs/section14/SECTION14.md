# Booster T2 Section 14

## Lateral Locomotion

Official API:

    B1LocoClient::Move(vx, vy, vyaw)

Section 14 tests lateral-only movement:

    vx = 0
    vy != 0
    vyaw = 0

Development mapping:

    +vy -> intended LEFT
    -vy -> intended RIGHT

This mapping must be physically verified on the real Booster T2.

Development test speed:

    |vy| = 0.10 m/s

Development duration:

    1000 ms

These values are application test limits and are not claimed
to be physical T2 limits.

Every movement is followed by:

    Move(0, 0, 0)

No LowCmd.
No rt/joint_ctrl.
No custom gait.
No WBC/MPC/ZMP controller.

