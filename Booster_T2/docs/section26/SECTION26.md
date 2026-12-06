# Booster T2 Section 26

## Action / behavior sequencing

Section 26 adds application-level sequencing.

It does not create a custom motion controller.

It sequences already-approved high-level actions.

Architecture:

    ActionSequenceDefinition
             |
             v
    ActionSequenceExecutor
             |
             +-- Section 25 validation
             |
             +-- ActionSequenceBackend
             |
             +-- stop on validation failure
             +-- stop on execution failure
             +-- stop on timeout
             |
             v
       COMPLETED / FAILED

The executor validates every step before asking the backend
to execute it.

A later failed step does not cause remaining steps to execute.

## Demo sequence

The mock demo sequence is:

    WaveHand
        ->
    HandOnChestGreeting
        ->
    WholeBodyDance

This does not imply that the physical robot should execute
these actions back-to-back without action-specific completion
feedback.

Physical completion semantics remain dependent on the official
Booster action/status interface.

## Section 26 real policy

Real probe is status-only.

Allowed:

    WaitForService()
    GetMode()

Not executed:

    WaveHand()
    Handshake()
    HandOnChestGreeting()
    WholeBodyDance()
    LieDown()
    GetUp()
    trained trajectory actions

No physical sequence is sent.

## Not used

    LowCmd
    rt/joint_ctrl
    ArmController
    UpperBodyCustomControl
    direct joint commands
    custom gait
    custom motion controller

