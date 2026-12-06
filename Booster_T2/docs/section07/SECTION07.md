# Booster T2 Section 07

# Robot Mode and Status APIs

## Purpose

Section 07 reads robot mode and runtime status.

This section does not change robot mode.

## SDK APIs

B1LocoClient provides:

    GetMode(GetModeResponse &)

and:

    GetStatus(GetStatusResponse &)

GetMode returns:

    RobotMode mode_

GetStatus returns:

    RobotMode current_mode_
    BodyControl current_body_control_
    vector<Action> current_actions_

## Important safety boundary

This section MUST NOT call:

    ChangeMode()

It also does not call:

    Move()
    GetUp()
    RotateHead()
    arm APIs
    hand APIs
    gripper APIs

This section is read-only.

## Real execution

Later:

    ./booster_real_mode_status_probe <interface> 0

Example only:

    ./booster_real_mode_status_probe eth0 0

Do not assume eth0.

## Acceptance

PASS requires:

- ChannelFactory initializes
- B1LocoClient initializes
- WaitForService succeeds
- GetMode returns 0
- GetStatus returns 0
- current mode is printable
- body-control value is printable
- active actions are printable
- no ChangeMode call occurs
- no command API occurs

