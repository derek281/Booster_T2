# Booster T2 Section 18

## Head Control

Verified local SDK methods:

    RotateHead(float pitch, float yaw)

    RotateHeadWithTime(
        float pitch,
        float yaw,
        int time_millis)

    RotateHeadWithDirection(
        int pitch_direction,
        int yaw_direction)

Verified units:

    pitch: rad
    yaw: rad
    time_millis: ms

Verified directional arguments:

    pitch_direction = -1 / 0 / +1
    yaw_direction   = -1 / 0 / +1

The SDK states that RotateHeadWithDirection is clamped by the
configured head joint limits.

No numeric physical joint limits were established by the
Section 18 inspection.

Application development test limits:

    |pitch| <= 0.30 rad
    |yaw|   <= 0.30 rad
    time    <= 3000 ms

These are NOT Booster T2 hardware limits.

Physical test target:

    pitch = +0.10 rad
    yaw   = +0.15 rad
    time  = 1000 ms

Then:

    RotateHeadWithTime(0, 0, 1000)

The physical meaning of zero angles is not assumed until tested.

No custom head controller.
No low-level motor command.
No rt/joint_ctrl.

