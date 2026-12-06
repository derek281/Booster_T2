# Booster T2 Section 28

## Keyboard teleoperation

Section 28 maps keyboard input onto the existing Section 17
LocomotionCommand and LocomotionSupervisor contract.

It does not create a new motion controller.

## Mapping

    W       +vx   forward
    S       -vx   backward
    A       +vy   left
    D       -vy   right
    Q       +vyaw positive-yaw / development left-turn mapping
    E       -vyaw negative-yaw / development right-turn mapping
    SPACE   zero velocity / stop
    X       stop and quit
    ESC     stop and quit

Development values reuse the already validated Section 16/17 values:

    |vx|   = 0.08 m/s
    |vy|   = 0.06 m/s
    |vyaw| = 0.15 rad/s

Each motion event carries:

    duration_ms = 1000

The Section 17 supervisor remains authoritative for whether a
non-zero motion request may proceed.

## Existing Section 17 limits

    |vx|   <= 1.50 m/s
    |vy|   <= 0.50 m/s
    |vyaw| <= 1.00 rad/s

(Raised on 2026-10-02 from 0.25 / 0.25 / 0.50; pinned by tests/test_speed_limits.cpp.)

Section 28 does not create its own competing motion limits.

## Stop behavior

The validated project stop convention is:

    B1LocoClient::Move(0.0F, 0.0F, 0.0F)

Section 17 already attempts zero motion when a supervised movement is
rejected.

Therefore STOP and QUIT requests resolve toward zero velocity and do
not require authorization for another non-zero command.

## Keyboard key-release limitation

A simple Linux terminal using termios provides character/key-press
events, not reliable key-up events.

Section 28 therefore does NOT claim key-release detection.

Instead the application model is:

    key press
       ->
    bounded LocomotionCommand
       ->
    Section 17 supervisor

and SPACE/QUIT explicitly request zero velocity.

A later continuously streaming physical teleop implementation may add
a heartbeat/deadman timeout, but must not pretend terminal key-up events
exist.

## Physical execution policy

Section 28 real probe is status-only.

Allowed:

    WaitForService()
    GetMode()

Not executed:

    ChangeMode()
    Move()
    MoveCommand()

Physical keyboard motion remains TEST LATER.

## Not used

    LowCmd
    rt/joint_ctrl
    direct joint commands
    custom gait controller
    custom balance controller
    replacement safety controller

