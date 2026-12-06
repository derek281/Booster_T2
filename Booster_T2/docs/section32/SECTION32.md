# Section 32 — Application State Machine

## Purpose

Section 32 implements an application-level supervisory state machine.

It coordinates software workflow only.

It is not:

- a motion controller
- a gait controller
- a robot safety controller
- a replacement for Booster built-in safety
- a direct SDK command interface

## States

- STARTUP
- IDLE
- READY
- ACTIVE
- PAUSED
- ERROR
- SHUTDOWN

## Main transitions

STARTUP -> IDLE

IDLE -> READY

READY -> ACTIVE

ACTIVE -> PAUSED

PAUSED -> ACTIVE

ACTIVE -> READY

Any operating state may transition to ERROR or SHUTDOWN where explicitly allowed.

ERROR may recover to IDLE.

SHUTDOWN is terminal.

## Safety boundary

Section 32 does not instantiate B1LocoClient and does not call Move, ChangeMode,
LowCmd, rt/joint_ctrl, ArmController, gripper control, hand control, or any
physical robot execution API.

The state machine represents application workflow only.
