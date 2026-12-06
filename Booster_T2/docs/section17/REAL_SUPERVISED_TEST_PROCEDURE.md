# Section 17 Physical Supervised Locomotion Test

## Stage A - service/status only

    cd ~/robot_project/booster_t2/build

    ./booster_real_supervised_motion_probe <interface> 0

No movement is sent.

## Stage B - execute without deadman

    ./booster_real_supervised_motion_probe <interface> 0 --execute

Expected:

    BLOCKED
    motion_commands_sent=0

## Stage C - physical supervised test

Only with the real T2 upright, stable, clear area, and operator
ready:

    ./booster_real_supervised_motion_probe <interface> 0 --execute --deadman

Expected sequence:

    WaitForService
    GetMode
    ChangeMode(kWalking)
    GetMode
    supervisor evaluation
    Move(0.08, 0, 0)
    wait 1000 ms
    Move(0, 0, 0)
    ChangeMode(kPrepare)

The application supervisor does not replace any Booster hardware,
firmware, controller, or built-in safety behavior.

