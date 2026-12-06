# Booster T2 Section 13

## Forward / Backward Locomotion

Official high-level API:

    B1LocoClient::ChangeMode(
        RobotMode::kWalking)

    B1LocoClient::Move(
        vx,
        vy,
        vyaw)

Movement contract:

    vx   = X linear velocity
    vy   = Y linear velocity
    vyaw = yaw velocity

Section 13 only tests:

    forward
    backward
    stop

The development test uses:

    |vx| = 0.10 m/s
    vy = 0
    vyaw = 0
    duration = 1000 ms

These are application development test values and are not
claimed to be Booster T2 physical limits.

Each motion command is followed by:

    Move(0, 0, 0)

No LowCmd or rt/joint_ctrl publisher is used.

No custom gait controller is implemented.

