# Section 18 Real Head Test

## Stage A - status only

    cd ~/robot_project/booster_t2/build

    ./booster_real_head_control_probe <BOOSTER_INTERFACE> 0

Expected:

    Loco service queried
    GetMode queried
    head_commands_sent=0

## Stage B - physical test

Only when the real T2 is connected and stable:

    ./booster_real_head_control_probe <BOOSTER_INTERFACE> 0 --execute

Sequence:

    RotateHeadWithTime(+0.10, +0.15, 1000)

    wait

    RotateHeadWithTime(0, 0, 1000)

Observe and record:

- physical pitch sign
- physical yaw sign
- actual zero-angle pose
- T2 server acceptance
- any server-side limit behavior

The application values are intentionally small test values.

