# Section 35 — ROS 2 Teleop

## Purpose

Section 35 adds ROS 2 velocity-command ingress for Booster T2 application
teleoperation.

This section validates ROS teleop behavior in software only.

Physical Booster SDK execution is intentionally disabled.

## Topics

### Command

`/booster_t2/teleop/cmd_vel`

Type:

`geometry_msgs/msg/Twist`

Mappings:

- linear.x -> vx
- linear.y -> vy
- angular.z -> vyaw

### Deadman

`/booster_t2/teleop/deadman`

Type:

`std_msgs/msg/Bool`

Deadman must be true before a velocity request is accepted.

### Execute request

`/booster_t2/teleop/execute_enable`

Type:

`std_msgs/msg/Bool`

This represents operator intent only in Section 35.

It does not enable physical SDK execution.

### Status

`/booster_t2/teleop/status`

Type:

`std_msgs/msg/String`

JSON decision output.

## Limits

- |vx| <= 1.50 m/s
- |vy| <= 0.50 m/s
- |vyaw| <= 1.00 rad/s

(Raised on 2026-10-02 from 0.25 / 0.25 / 0.50.)

## Watchdog

Default:

500 ms.

If no fresh command arrives within the watchdog interval, the teleop state
becomes STOP_REQUIRED with WATCHDOG_TIMEOUT.

## Deadman behavior

Deadman release immediately changes the teleop state to STOP_REQUIRED and
zeroes the accepted software command.

## Wrapper integration

Valid teleop requests are converted to `WrapperOperationRequest` with
operation `LOCOMOTION`.

For Section 35:

`request.execute = false`

and the wrapper itself remains:

`execution_enabled = false`

Therefore no physical Booster SDK command can be emitted from this section.

## Safety / architecture

Section 35 does not implement:

- custom gait control
- custom motion control
- custom safety control
- LowCmd
- rt/joint_ctrl
- direct joint position/velocity/torque control
- B1LocoClient
- ChannelPublisher

A physical high-level SDK backend may be integrated only after explicit robot
testing and through already validated project supervision.
