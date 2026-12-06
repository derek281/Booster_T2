# Booster T2 Section 29

## Gamepad teleoperation

Section 29 uses the Linux joystick API:

    /dev/input/js*

Header:

    linux/joystick.h

The official local kernel header defines:

    struct js_event
    {
        __u32 time;
        __s16 value;
        __u8 type;
        __u8 number;
    };

Relevant event types:

    JS_EVENT_BUTTON
    JS_EVENT_AXIS
    JS_EVENT_INIT

No external gamepad library is required.

## Architecture

    Linux gamepad
          |
          v
    js_event state
          |
          v
    axis normalization
          |
          v
    deadzone
          |
          v
    gamepad mapper
          |
          v
    LocomotionCommand
          |
          v
    Section 17 LocomotionSupervisor
          |
          v
    high-level B1LocoClient path

Section 29 does not create a motion controller.

## Default application mapping

Axis/button numbers are configurable.

Development defaults:

    axis_vx      = 1
    axis_vy      = 0
    axis_vyaw    = 3
    deadman      = button 4

These are application defaults only.

They are NOT claimed to match every Xbox, PlayStation, or generic
USB controller.

Real hardware mapping must be validated when a controller is attached.

## Axis mapping

Typical joystick convention:

    stick up -> negative Y

Therefore:

    vx = -left_y

Horizontal values preserve application sign:

    vy   = left_x
    vyaw = right_x

Development speed scale reuses Section 28:

    max teleop vx   = 0.08 m/s
    max teleop vy   = 0.06 m/s
    max teleop vyaw = 0.15 rad/s

These remain below Section 17 limits:

    |vx|   <= 1.50 m/s
    |vy|   <= 0.50 m/s
    |vyaw| <= 1.00 rad/s

(Raised on 2026-10-02 from 0.25 / 0.25 / 0.50; pinned by tests/test_speed_limits.cpp.)

## Deadzone

Default:

    0.15 normalized units

Values inside the deadzone resolve to zero.

Values outside the deadzone are rescaled continuously into the
remaining normalized range.

## Stop behavior

STOP is required when:

    deadman released
    sticks neutral
    device disconnected
    read failure
    Section 17 rejects motion

The established zero-velocity convention remains:

    Move(0,0,0)

No physical Move() is executed in Section 29.

## Real probe

The initial real-device probe is read-only.

It may:

    open /dev/input/js*
    query axis count
    query button count
    query device name

It does not initialize Booster motion and does not call:

    Move()
    MoveCommand()
    ChangeMode()

## Device permissions

The development user may require read permission on /dev/input/js*.

Do not change groups or udev rules until a physical device exists and
its actual ownership/permissions are known.

## Excluded

    LowCmd
    rt/joint_ctrl
    direct joint command
    custom gait controller
    custom balance controller
    replacement safety controller

