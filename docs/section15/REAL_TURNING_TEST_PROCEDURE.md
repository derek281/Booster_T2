# Section 15 Real Turning / Yaw Test

## Requirements

Robot must be:

- upright
- stable
- on level floor
- in a clear area

Provide clearance around the ENTIRE robot because turning changes
the robot's orientation and can move feet outside the original footprint.

Keep emergency stop immediately accessible.

## Stage A - Status only

    cd ~/robot_project/booster_t2/build

    ./booster_real_turning_motion_probe <interface> 0

No movement command is sent.

## Stage B - Physical execution

Only after Stage A confirms the Loco service:

    ./booster_real_turning_motion_probe <interface> 0 --execute

Sequence:

    ChangeMode(kWalking)

    Move(0, 0, +0.20)
    wait 1 second
    Move(0, 0, 0)

    wait

    Move(0, 0, -0.20)
    wait 1 second
    Move(0, 0, 0)

    ChangeMode(kPrepare)

## Direction convention

Initial application convention:

    +vyaw = intended LEFT / CCW
    -vyaw = intended RIGHT / CW

Physically verify the result.

If the real robot direction is reversed, update only the application
direction mapping.

