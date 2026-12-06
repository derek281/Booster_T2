# Section 14 Physical Lateral Test

## Requirements

Robot must be:

- upright
- stable
- on level floor
- in a clear test area

Provide significant clearance on BOTH sides.

Keep emergency stop immediately accessible.

## Stage A

Read-only:

    cd ~/robot_project/booster_t2/build

    ./booster_real_lateral_motion_probe <interface> 0

No motion command is sent.

## Stage B

Only after the Loco service is confirmed:

    ./booster_real_lateral_motion_probe <interface> 0 --execute

Sequence:

    ChangeMode(kWalking)

    Move(0, +0.10, 0)
    wait 1 second
    Move(0, 0, 0)

    Move(0, -0.10, 0)
    wait 1 second
    Move(0, 0, 0)

    ChangeMode(kPrepare)

## Important direction validation

The software initially maps:

    +vy = LEFT
    -vy = RIGHT

Physically observe the first short movement.

If the real T2 direction is reversed:

    +vy = RIGHT
    -vy = LEFT

then update the application mapping.

Do not treat a reversed direction convention as an SDK failure.

