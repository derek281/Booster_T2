# Booster T2 Section 16

## Omnidirectional Locomotion

Official high-level interface:

    B1LocoClient::Move(vx, vy, vyaw)

Section 16 combines:

    forward/backward
    lateral
    yaw

into one command.

Development combined command:

    vx   = 0.08 m/s
    vy   = 0.06 m/s
    vyaw = 0.15 rad/s

and the opposite signed vector.

Application validation limits:

    |vx|   <= 1.50 m/s
    |vy|   <= 0.50 m/s
    |vyaw| <= 1.00 rad/s

(Raised on 2026-10-02 from 0.25 / 0.25 / 0.50; pinned by tests/test_speed_limits.cpp.)

    duration <= 3000 ms

These are application development-test limits.

They are NOT declared Booster T2 physical limits.

Every physical movement segment is followed by:

    Move(0, 0, 0)

The robot is then returned to:

    RobotMode::kPrepare

No custom gait controller.
No LowCmd.
No rt/joint_ctrl.
No WBC/MPC/ZMP.

