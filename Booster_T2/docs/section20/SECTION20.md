# Booster T2 Section 20

## Official Built-In Upper-Body Actions

Allowed architecture:

    application
        |
        v
    B1LocoClient RPC
        |
        v
    Booster built-in controller / action service

Forbidden / unused:

    LowCmd
    rt/joint_ctrl
    ArmController
    direct joint publisher
    custom arm controller

Verified T2 capabilities from SDK 1.7.3:

    WaveHand
        T2 supported
        T2 START only
        manual stop request refused

    Handshake
        T2 listed as supported
        factory action capability required

    HandOnChestGreeting
        T2-only API ID verified

    WholeBodyDance
        BowAndArrow       T2
        CharlestonDance   T2

Real probe defaults to STATUS ONLY.

A real action is sent only with:

    --execute

The automatic execution probe currently uses only:

    WaveHand(kHandOpen)

because the exact local B1LocoClient signature is verified.

The exact wrapper signatures for HandOnChestGreeting and
WholeBodyDance must be captured from the local SDK before those
calls are added to the real execution path.

