# Section 16 Physical Omnidirectional Test

## Requirements

The robot must be:

- upright
- stable
- on a flat level floor
- in a large clear test area

Omnidirectional movement can translate and rotate simultaneously.

Provide clearance in ALL directions.

Keep emergency stop immediately accessible.

## Stage A - Status only

    cd ~/robot_project/booster_t2/build

    ./booster_real_omni_motion_probe <interface> 0

No movement command is sent.

## Stage B - Physical execution

Only after Stage A confirms the Loco service:

    ./booster_real_omni_motion_probe <interface> 0 --execute

Sequence:

    ChangeMode(kWalking)

    Move(+0.08, +0.06, +0.15)
    wait 1 second
    Move(0, 0, 0)

    wait

    Move(-0.08, -0.06, -0.15)
    wait 1 second
    Move(0, 0, 0)

    ChangeMode(kPrepare)

## Direction convention

The software passes the numeric values directly to the official SDK.

Physical interpretation of:

    +vy / -vy
    +vyaw / -vyaw

must still be observed on the real T2.

